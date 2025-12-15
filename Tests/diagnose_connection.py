"""
Diagnostic script to identify database connection issues
"""
import asyncio
import sys
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine
from sqlalchemy import text

# Load environment variables from project root
project_root = Path(__file__).parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path)

async def diagnose_connection():
    """Diagnose database connection issues"""
    print("=" * 60)
    print("Database Connection Diagnostic")
    print("=" * 60)
    
    # Check .env file
    print("\n1. Checking .env file...")
    if not env_path.exists():
        print(f"   ❌ .env file not found at: {env_path}")
        return False
    print(f"   ✅ .env file exists at: {env_path}")
    
    # Check DATABASE_URL
    database_url = os.getenv("DATABASE_URL")
    if not database_url:
        print("   ❌ DATABASE_URL not found in environment")
        print("   💡 Make sure DATABASE_URL is set in .env file")
        return False
    
    # Parse and display URL (masked)
    print(f"   ✅ DATABASE_URL found")
    
    # Parse URL components
    try:
        if "://" in database_url:
            protocol, rest = database_url.split("://", 1)
            if "@" in rest:
                auth, host_db = rest.split("@", 1)
                if ":" in auth:
                    user, password = auth.split(":", 1)
                    print(f"   Protocol: {protocol}")
                    print(f"   User: {user}")
                    print(f"   Password: {'*' * len(password)}")
                else:
                    user = auth
                    print(f"   Protocol: {protocol}")
                    print(f"   User: {user}")
                
                if ":" in host_db:
                    host_port, db = host_db.split("/", 1)
                    if ":" in host_port:
                        host, port = host_port.split(":", 1)
                        print(f"   Host: {host}")
                        print(f"   Port: {port}")
                    else:
                        host = host_port
                        print(f"   Host: {host}")
                        print(f"   Port: (default)")
                    
                    if "?" in db:
                        db_name = db.split("?")[0]
                    else:
                        db_name = db
                    print(f"   Database: {db_name}")
                else:
                    print(f"   Host/DB: {host_db}")
            else:
                print(f"   URL format: {database_url[:50]}...")
        else:
            print(f"   URL format: {database_url[:50]}...")
    except Exception as e:
        print(f"   ⚠️  Could not parse URL: {e}")
    
    # Check for placeholder values
    print("\n2. Checking for placeholder values...")
    if "localhost" in database_url or "127.0.0.1" in database_url:
        print("   ⚠️  WARNING: URL contains localhost/127.0.0.1")
        print("   💡 If this is a remote database, update DATABASE_URL in .env")
    if "user:password" in database_url or "user" in database_url.lower():
        print("   ⚠️  WARNING: URL may contain placeholder credentials")
        print("   💡 Make sure you're using actual database credentials")
    
    # Test connection
    print("\n3. Testing database connection...")
    try:
        engine = create_async_engine(
            database_url,
            echo=False,
            connect_args={
                "server_settings": {
                    "application_name": "sbtech_diagnostic"
                }
            }
        )
        
        print("   Attempting to connect...")
        async with engine.connect() as conn:
            # Test basic query
            result = await conn.execute(text("SELECT version()"))
            version_row = result.fetchone()
            print(f"   ✅ Connection successful!")
            print(f"   PostgreSQL version: {version_row[0][:60]}...")
            
            # Check for tables
            result = await conn.execute(text("""
                SELECT COUNT(*) 
                FROM information_schema.tables 
                WHERE table_schema = 'public'
            """))
            table_count_row = result.fetchone()
            print(f"   Tables in public schema: {table_count_row[0]}")
            
            await engine.dispose()
            return True
            
    except Exception as e:
        error_msg = str(e)
        print(f"   ❌ Connection failed")
        print(f"   Error: {error_msg}")
        
        # Provide specific guidance
        print("\n4. Troubleshooting suggestions:")
        
        if "Connect call failed" in error_msg or "Errno 61" in error_msg:
            print("   • Connection refused - database server may not be running")
            print("   • Check if host and port are correct")
            print("   • Verify firewall/network allows connection")
            print("   • For Supabase: Use the connection pooler URL")
            
        elif "password authentication failed" in error_msg.lower():
            print("   • Authentication failed - check username and password")
            print("   • Verify credentials in .env file")
            
        elif "database" in error_msg.lower() and "does not exist" in error_msg.lower():
            print("   • Database does not exist")
            print("   • Create the database or check database name")
            
        elif "timeout" in error_msg.lower():
            print("   • Connection timeout")
            print("   • Check network connectivity")
            print("   • Verify host is reachable")
            
        elif "SSL" in error_msg or "certificate" in error_msg.lower():
            print("   • SSL/TLS connection issue")
            print("   • May need to adjust SSL settings")
            
        else:
            print(f"   • Unexpected error: {type(e).__name__}")
            print("   • Check database server logs")
            print("   • Verify connection string format")
        
        print("\n5. Connection string format should be:")
        print("   postgresql+asyncpg://username:password@host:port/database")
        print("   Example: postgresql+asyncpg://user:pass@db.example.com:5432/mydb")
        
        try:
            await engine.dispose()
        except:
            pass
        
        return False


if __name__ == "__main__":
    try:
        result = asyncio.run(diagnose_connection())
        print("\n" + "=" * 60)
        if result:
            print("✅ Diagnosis complete - Connection successful!")
        else:
            print("❌ Diagnosis complete - Connection failed")
            print("   Review the suggestions above to fix the issue")
        print("=" * 60)
        sys.exit(0 if result else 1)
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

