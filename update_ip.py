#!/usr/bin/env python3
"""
GoDaddy DDNS Updater
Updates A record for a domain when public IP changes.
Run with: python update_ip.py (from virtual environment)
"""
import requests
import os
import time
import sys
from typing import Optional

# ===== CONFIGURATION =====
GODADDY_API_KEY = "Aa6shyL5wyT_6A3oufmY9A1GTgugxShktN"
GODADDY_API_SECRET = "ApdfMMBMc98ixGioUGfVWU"

# Example: "example.com"
DOMAIN = "aamitai.com"

# Record name: "@" for root, "api" for api.your-domain.com, etc.
# Note: Just the subdomain name, not the full domain
RECORD_NAME = "api"  

# TTL in seconds (600 = 10 minutes)
TTL = 600

# How often to check (seconds)
CHECK_INTERVAL = 60  # 1 minute

# Public IP service (simple and reliable)
IP_CHECK_URL = "https://api.ipify.org"


# ===== FUNCTIONS =====

def get_public_ip() -> str:
    """Get current public IPv4 address."""
    try:
        resp = requests.get(IP_CHECK_URL, timeout=10)
        resp.raise_for_status()
        return resp.text.strip()
    except Exception as e:
        raise RuntimeError(f"Failed to get public IP: {e}")


def get_current_dns_ip() -> Optional[str]:
    """Get current A record IP from GoDaddy for the given domain and record."""
    url = f"https://api.godaddy.com/v1/domains/{DOMAIN}/records/A/{RECORD_NAME}"
    headers = {
        "Authorization": f"sso-key {GODADDY_API_KEY}:{GODADDY_API_SECRET}",
        "Accept": "application/json"
    }
    resp = requests.get(url, headers=headers, timeout=10)
    
    if resp.status_code == 404:
        # Record doesn't exist yet, that's OK
        return None
    elif resp.status_code == 403:
        raise RuntimeError(
            f"Access denied (403). Your API key doesn't have permission to access domain '{DOMAIN}'. "
            f"Please verify:\n"
            f"  1. The API key has DNS management permissions\n"
            f"  2. The domain '{DOMAIN}' is in your GoDaddy account\n"
            f"  3. The API key is associated with the correct account"
        )
    elif resp.status_code == 401:
        raise RuntimeError(
            f"Authentication failed (401). Please check your API_KEY and API_SECRET are correct."
        )
    elif resp.status_code != 200:
        raise RuntimeError(f"Failed to get DNS record: {resp.status_code} {resp.text}")

    data = resp.json()
    if not data:
        return None
    # GoDaddy returns a list of records; we take the first
    return data[0].get("data")


def update_dns_ip(new_ip: str):
    """Update GoDaddy A record with the new IP."""
    url = f"https://api.godaddy.com/v1/domains/{DOMAIN}/records/A/{RECORD_NAME}"
    headers = {
        "Authorization": f"sso-key {GODADDY_API_KEY}:{GODADDY_API_SECRET}",
        "Content-Type": "application/json",
        "Accept": "application/json"
    }
    payload = [
        {
            "data": new_ip,
            "ttl": TTL
        }
    ]
    resp = requests.put(url, headers=headers, json=payload, timeout=10)
    
    if resp.status_code == 403:
        raise RuntimeError(
            f"Access denied (403). Your API key doesn't have permission to update domain '{DOMAIN}'. "
            f"Please verify the API key has DNS management permissions."
        )
    elif resp.status_code == 401:
        raise RuntimeError(
            f"Authentication failed (401). Please check your API_KEY and API_SECRET are correct."
        )
    elif resp.status_code not in (200, 201, 204):
        raise RuntimeError(f"Failed to update DNS record: {resp.status_code} {resp.text}")


def test_godaddy_api() -> bool:
    """Test GoDaddy API connection and credentials."""
    print("Testing GoDaddy API connection...")
    headers = {
        "Authorization": f"sso-key {GODADDY_API_KEY}:{GODADDY_API_SECRET}",
        "Accept": "application/json"
    }
    
    try:
        # First try: Test with domain availability check (like the curl example)
        test_domain = "example.guru"
        url = f"https://api.godaddy.com/v1/domains/available?domain={test_domain}"
        resp = requests.get(url, headers=headers, timeout=10)
        
        if resp.status_code == 200:
            print(f"✅ GoDaddy API connection successful!")
            data = resp.json()
            available = data.get('available', 'unknown')
            print(f"   Test domain '{test_domain}' available: {available}")
            return True
        
        # Second try: Test with actual domain DNS records (more reliable)
        print(f"⚠️  Domain availability check returned {resp.status_code}, trying DNS records endpoint...")
        url = f"https://api.godaddy.com/v1/domains/{DOMAIN}/records/A/{RECORD_NAME}"
        resp2 = requests.get(url, headers=headers, timeout=10)
        
        if resp2.status_code == 200:
            print(f"✅ GoDaddy API connection successful! (verified via DNS records)")
            data = resp2.json()
            if data:
                current_ip = data[0].get("data", "N/A")
                print(f"   Current DNS record for {RECORD_NAME}.{DOMAIN}: {current_ip}")
            else:
                print(f"   No existing DNS record found (will be created on first update)")
            return True
        elif resp2.status_code == 401:
            print(f"❌ GoDaddy API authentication failed (401 Unauthorized)")
            print(f"   Please check your API_KEY and API_SECRET")
            return False
        elif resp2.status_code == 403:
            print(f"❌ GoDaddy API access denied (403 Forbidden)")
            print(f"   Your API key may not have permission to access domain: {DOMAIN}")
            print(f"   Response: {resp2.text[:200]}")
            return False
        elif resp2.status_code == 404:
            print(f"⚠️  DNS record not found (404) - this is OK, it will be created on first update")
            return True
        else:
            print(f"⚠️  GoDaddy API returned status {resp2.status_code}: {resp2.text[:200]}")
            return False
            
    except requests.exceptions.RequestException as e:
        print(f"❌ Failed to connect to GoDaddy API: {e}")
        return False
    except Exception as e:
        print(f"❌ Unexpected error testing API: {e}")
        import traceback
        traceback.print_exc()
        return False


def loop_ddns():
    """Main loop: check public IP and update GoDaddy if it changed."""
    last_ip = None
    print(f"Starting GoDaddy DDNS updater for {RECORD_NAME}.{DOMAIN} (TTL={TTL})")
    print(f"Checking every {CHECK_INTERVAL} seconds...")
    print()
    
    while True:
        try:
            current_ip = get_public_ip()
            dns_ip = get_current_dns_ip()

            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            
            if current_ip != dns_ip:
                print(f"[{timestamp}] [CHANGE] Public IP: {current_ip}, DNS IP: {dns_ip or 'None'} -> updating...")
                update_dns_ip(current_ip)
                print(f"[{timestamp}] [OK] ✅ Updated {RECORD_NAME}.{DOMAIN} -> {current_ip}")
                last_ip = current_ip
            else:
                # Only log when IP changes or on first run
                if current_ip != last_ip:
                    print(f"[{timestamp}] [OK] No change. IP still {current_ip} (DNS: {dns_ip or 'None'})")
                    last_ip = current_ip

        except KeyboardInterrupt:
            print("\n\n[INFO] Stopping DDNS updater...")
            break
        except Exception as e:
            timestamp = time.strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] [ERROR] {e}")
            # Don't exit on error, just log and continue
            # This allows the script to recover from temporary network issues

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    if "YOUR_API_KEY_HERE" in GODADDY_API_KEY or "YOUR_API_SECRET_HERE" in GODADDY_API_SECRET:
        print("Please set GODADDY_API_KEY and GODADDY_API_SECRET (env vars or in the script).")
        sys.exit(1)
    
    # Test API connection first
    print("=" * 60)
    print("GoDaddy DDNS Updater - Pre-flight Check")
    print("=" * 60)
    
    api_test_passed = test_godaddy_api()
    
    if not api_test_passed:
        print("\n⚠️  API test failed, but continuing anyway...")
        print("   The script will attempt to run, but may fail when accessing DNS records.")
        print("   Please verify your GoDaddy API credentials if you encounter errors.")
        print("=" * 60)
        # Only prompt if running interactively (has TTY)
        if sys.stdin.isatty():
            try:
                response = input("\nContinue anyway? (y/n): ").strip().lower()
                if response != 'y':
                    print("Exiting...")
                    sys.exit(1)
            except (EOFError, KeyboardInterrupt):
                print("\nExiting...")
                sys.exit(1)
        else:
            print("\n⚠️  Running in non-interactive mode, continuing anyway...")
    else:
        print(f"\n✅ API credentials verified. Starting DDNS updater...")
        print("=" * 60)
    
    print()
    
    # Start the main loop
    loop_ddns()