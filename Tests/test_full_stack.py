"""
Full stack test: Server + Database connection
"""
import asyncio
import sys
import os
from pathlib import Path
from dotenv import load_dotenv
from fastapi.testclient import TestClient
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

# Load environment variables from project root
project_root = Path(__file__).parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path)

# Add project root to path for imports
sys.path.insert(0, str(project_root))

from app.main import app
from app.core.config import settings


def test_env_loading():
    """Test that environment variables are loaded correctly"""
    print("=" * 60)
    print("1. Environment Variables Check")
    print("=" * 60)
    
    database_url = os.getenv("DATABASE_URL") or settings.database_url
    secret_key = os.getenv("SECRET_KEY") or settings.secret_key
    
    # Mask sensitive info
    if database_url and "@" in database_url:
        parts = database_url.split("@")
        if "://" in parts[0]:
            protocol = parts[0].split("://")[0]
            user_part = parts[0].split("://")[1]
            if ":" in user_part:
                user = user_part.split(":")[0]
                masked_url = f"{protocol}://{user}:***@{parts[1]}"
            else:
                masked_url = database_url
        else:
            masked_url = database_url
    else:
        masked_url = database_url
    
    print(f"✅ DATABASE_URL: {masked_url[:80]}...")
    print(f"✅ SECRET_KEY: {'*' * 20}... (length: {len(secret_key)})")
    print(f"✅ API_PREFIX: {settings.api_prefix}")
    print(f"✅ CORS_ORIGINS: {settings.cors_origins}")
    print()
    return database_url


async def test_db_connection(database_url):
    """Test database connection"""
    print("=" * 60)
    print("2. Database Connection Test")
    print("=" * 60)
    
    try:
        engine = create_async_engine(
            database_url,
            echo=False,
        )
        
        async with engine.connect() as conn:
            # Test basic query
            result = await conn.execute(text("SELECT version()"))
            version_row = result.fetchone()
            print(f"✅ Database connection successful!")
            print(f"   PostgreSQL version: {version_row[0][:60]}...")
            
            # Check for existing tables
            result = await conn.execute(text("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public' 
                ORDER BY table_name
            """))
            tables = result.fetchall()
            table_names = [t[0] for t in tables]
            
            if table_names:
                print(f"   Found {len(table_names)} tables: {', '.join(table_names[:5])}")
                if len(table_names) > 5:
                    print(f"   ... and {len(table_names) - 5} more")
            else:
                print("   ⚠️  No tables found - you may need to run migrations")
            
            await engine.dispose()
            return True
            
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        print(f"   Error type: {type(e).__name__}")
        if "Connect call failed" in str(e):
            print("   💡 This usually means:")
            print("      - Database server is not accessible")
            print("      - Wrong host/port in DATABASE_URL")
            print("      - Firewall blocking connection")
        elif "password authentication failed" in str(e).lower():
            print("   💡 Authentication failed - check username/password")
        elif "database" in str(e).lower() and "does not exist" in str(e).lower():
            print("   💡 Database does not exist - create it first")
        await engine.dispose()
        return False


def test_server_endpoints():
    """Test server endpoints"""
    print("=" * 60)
    print("3. Server Endpoints Test")
    print("=" * 60)
    
    try:
        client = TestClient(app)
        
        # Test health endpoint
        print("Testing /health endpoint...")
        response = client.get("/health")
        assert response.status_code == 200, f"Health check failed: {response.status_code}"
        print(f"   ✅ /health: {response.json()}")
        
        # Test root endpoint
        print("Testing / endpoint...")
        response = client.get("/")
        assert response.status_code == 200, f"Root endpoint failed: {response.status_code}"
        print(f"   ✅ /: {response.json()}")
        
        # Test API endpoints (should require auth)
        print("Testing /api/companies (should require auth)...")
        response = client.get("/api/companies")
        # Should return 401 or 403 (unauthorized)
        assert response.status_code in [401, 403], f"Unexpected status: {response.status_code}"
        print(f"   ✅ /api/companies: Correctly requires authentication ({response.status_code})")
        
        print()
        return True
        
    except Exception as e:
        print(f"❌ Server test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False


async def main():
    """Run all tests"""
    print("\n" + "=" * 60)
    print("SBTech Backend - Full Stack Test")
    print("=" * 60 + "\n")
    
    # Test 1: Environment
    database_url = test_env_loading()
    
    # Test 2: Database
    db_success = await test_db_connection(database_url)
    
    # Test 3: Server
    server_success = test_server_endpoints()
    
    # Summary
    print("=" * 60)
    print("Test Summary")
    print("=" * 60)
    print(f"Environment Variables: ✅")
    print(f"Database Connection: {'✅' if db_success else '❌'}")
    print(f"Server Endpoints: {'✅' if server_success else '❌'}")
    print("=" * 60)
    
    if db_success and server_success:
        print("\n🎉 All tests passed! Server is ready to use.")
        print("\nNext steps:")
        print("1. Run migrations: alembic upgrade head")
        print("2. Start server: uvicorn app.main:app --reload")
        print("3. Access docs: http://localhost:8000/docs")
    elif server_success:
        print("\n⚠️  Server works but database connection failed.")
        print("   Check your DATABASE_URL in .env file")
    else:
        print("\n❌ Some tests failed. Check the errors above.")
    
    return db_success and server_success


if __name__ == "__main__":
    try:
        result = asyncio.run(main())
        sys.exit(0 if result else 1)
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

