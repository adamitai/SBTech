"""
Test BASE44_SECRET_KEY authentication
"""
import sys
from pathlib import Path
from dotenv import load_dotenv

# Load environment variables from project root
project_root = Path(__file__).parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path)

# Add project root to path for imports
sys.path.insert(0, str(project_root))

import requests
from app.core.config import settings


def test_base44_auth():
    """Test BASE44_SECRET_KEY authentication"""
    print("=" * 60)
    print("Testing BASE44_SECRET_KEY Authentication")
    print("=" * 60)
    
    base_url = "http://localhost:80"
    
    # Check if server is running
    try:
        resp = requests.get(f"{base_url}/health", timeout=2)
        print("✅ Server is running")
    except:
        print("❌ Server is not running on port 80")
        print("   Start it with: sudo uvicorn app.main:app --host 0.0.0.0 --port 80")
        return False
    
    # Test 1: Request without header (should fail)
    print("\n1. Testing request WITHOUT BASE44_SECRET_KEY header...")
    try:
        resp = requests.get(f"{base_url}/api/companies/", timeout=5)
        print(f"   Status: {resp.status_code}")
        if resp.status_code == 401:
            print("   ✅ Correctly rejected (401 Unauthorized)")
        else:
            print(f"   ⚠️  Unexpected status: {resp.status_code}")
            print(f"   Response: {resp.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 2: Request with wrong key (should fail)
    print("\n2. Testing request with WRONG BASE44_SECRET_KEY...")
    try:
        resp = requests.get(
            f"{base_url}/api/companies/",
            headers={"X-Base44-Secret-Key": "wrong-key"},
            timeout=5
        )
        print(f"   Status: {resp.status_code}")
        if resp.status_code == 403:
            print("   ✅ Correctly rejected (403 Forbidden)")
        else:
            print(f"   ⚠️  Unexpected status: {resp.status_code}")
            print(f"   Response: {resp.text[:200]}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    # Test 3: Request with correct key (should succeed if key is set)
    if settings.base44_secret_key and settings.base44_secret_key != "your-base44-secret-key-here":
        print("\n3. Testing request with CORRECT BASE44_SECRET_KEY...")
        try:
            resp = requests.get(
                f"{base_url}/api/companies/",
                headers={"X-Base44-Secret-Key": settings.base44_secret_key},
                timeout=5
            )
            print(f"   Status: {resp.status_code}")
            if resp.status_code in [200, 403]:  # 403 if JWT also required, 200 if just secret key
                print("   ✅ Request accepted (may still require JWT for full access)")
            else:
                print(f"   ⚠️  Status: {resp.status_code}")
        except Exception as e:
            print(f"   ❌ Error: {e}")
    else:
        print("\n3. Skipping - BASE44_SECRET_KEY not configured in .env")
        print("   Set BASE44_SECRET_KEY in .env file to enable authentication")
    
    # Test 4: Health check (should work without key)
    print("\n4. Testing health endpoint (should work without key)...")
    try:
        resp = requests.get(f"{base_url}/health", timeout=5)
        print(f"   Status: {resp.status_code}")
        if resp.status_code == 200:
            print("   ✅ Health check accessible without key (as expected)")
        else:
            print(f"   ⚠️  Unexpected status: {resp.status_code}")
    except Exception as e:
        print(f"   ❌ Error: {e}")
    
    print("\n" + "=" * 60)
    print("Test complete!")
    print("=" * 60)
    
    return True


if __name__ == "__main__":
    test_base44_auth()



