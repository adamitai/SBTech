"""
Test database connection using environment variables from .env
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

async def test_db_connection():
    """Test database connection"""
    database_url = os.getenv("DATABASE_URL")
    
    if not database_url:
        print("❌ DATABASE_URL not found in environment variables")
        return False
    
    # Mask password in output
    display_url = database_url
    if "@" in database_url:
        parts = database_url.split("@")
        if ":" in parts[0]:
            user_pass = parts[0].split("://")[1] if "://" in parts[0] else parts[0]
            if ":" in user_pass:
                user = user_pass.split(":")[0]
                display_url = database_url.split(":")[0] + "://" + user + ":***@" + parts[1]
    
    print(f"Testing database connection to: {display_url}")
    
    try:
        engine = create_async_engine(
            database_url,
            echo=False,
        )
        
        async with engine.connect() as conn:
            # Test basic query
            result = await conn.execute(text("SELECT version()"))
            version = await result.fetchone()
            print(f"✅ Database connection successful!")
            print(f"   PostgreSQL version: {version[0][:50]}...")
            
            # Test if we can query information_schema (checks if we have basic access)
            result = await conn.execute(text("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public'"))
            table_count = await result.fetchone()
            print(f"   Public schema tables: {table_count[0]}")
            
            return True
            
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False
    finally:
        try:
            await engine.dispose()
        except:
            pass


if __name__ == "__main__":
    print("=" * 60)
    print("SBTech Backend - Remote Database Connection Test")
    print("=" * 60)
    
    try:
        result = asyncio.run(test_db_connection())
        print("=" * 60)
        sys.exit(0 if result else 1)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

