import requests
import os
import time
from typing import Optional

# ===== CONFIGURATION =====
GODADDY_API_KEY = os.getenv("GODADDY_API_KEY", "YOUR_API_KEY_HERE")
GODADDY_API_SECRET = os.getenv("GODADDY_API_SECRET", "YOUR_API_SECRET_HERE")

# Example: "example.com"
DOMAIN = "your-domain.com"

# Record name: "@" for root, "home" for home.your-domain.com, etc.
RECORD_NAME = "home"  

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
    if resp.status_code != 200:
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
    if resp.status_code not in (200, 201, 204):
        raise RuntimeError(f"Failed to update DNS record: {resp.status_code} {resp.text}")


def loop_ddns():
    """Main loop: check public IP and update GoDaddy if it changed."""
    last_ip = None
    print(f"Starting GoDaddy DDNS updater for {RECORD_NAME}.{DOMAIN} (TTL={TTL})")
    while True:
        try:
            current_ip = get_public_ip()
            dns_ip = get_current_dns_ip()

            if current_ip != dns_ip:
                print(f"[CHANGE] Public IP: {current_ip}, DNS IP: {dns_ip} -> updating...")
                update_dns_ip(current_ip)
                print(f"[OK] Updated {RECORD_NAME}.{DOMAIN} -> {current_ip}")
                last_ip = current_ip
            else:
                # Optional: only log when it changes; here we log every time
                if current_ip != last_ip:
                    print(f"[OK] No change. IP still {current_ip}")
                    last_ip = current_ip

        except Exception as e:
            print(f"[ERROR] {e}")

        time.sleep(CHECK_INTERVAL)


if __name__ == "__main__":
    if "YOUR_API_KEY_HERE" in GODADDY_API_KEY or "YOUR_API_SECRET_HERE" in GODADDY_API_SECRET:
        print("Please set GODADDY_API_KEY and GODADDY_API_SECRET (env vars or in the script).")
    else:
        loop_ddns()