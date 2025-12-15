"""
Test script to check server startup and basic functionality
"""
import sys
from pathlib import Path
from dotenv import load_dotenv
from fastapi.testclient import TestClient

# Load environment variables from project root
project_root = Path(__file__).parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path)

# Add project root to path for imports
sys.path.insert(0, str(project_root))

from app.main import app


def test_server_startup():
    """Test that the server can start and basic endpoints work"""
    print("=" * 50)
    print("SBTech Backend - Server Startup Test")
    print("=" * 50)
    
    try:
        client = TestClient(app)
        
        # Test root endpoint
        print("\n1. Testing root endpoint...")
        response = client.get("/")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        assert response.status_code == 200, "Root endpoint failed"
        print("   ✅ Root endpoint works!")
        
        # Test health endpoint
        print("\n2. Testing health endpoint...")
        response = client.get("/health")
        print(f"   Status: {response.status_code}")
        print(f"   Response: {response.json()}")
        assert response.status_code == 200, "Health endpoint failed"
        print("   ✅ Health endpoint works!")
        
        # Test API docs
        print("\n3. Testing API docs endpoint...")
        response = client.get("/docs")
        print(f"   Status: {response.status_code}")
        assert response.status_code == 200, "Docs endpoint failed"
        print("   ✅ API docs accessible!")
        
        # Test OpenAPI schema
        print("\n4. Testing OpenAPI schema...")
        response = client.get("/openapi.json")
        print(f"   Status: {response.status_code}")
        assert response.status_code == 200, "OpenAPI schema failed"
        schema = response.json()
        print(f"   ✅ OpenAPI schema loaded! ({len(schema.get('paths', {}))} endpoints)")
        
        print("\n" + "=" * 50)
        print("✅ Server startup test PASSED!")
        print("=" * 50)
        return True
        
    except Exception as e:
        print(f"\n❌ Server startup test FAILED: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    success = test_server_startup()
    sys.exit(0 if success else 1)

