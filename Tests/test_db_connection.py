"""
Test script to check database connection and server startup
"""
import asyncio
import sys
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy.ext.asyncio import create_async_engine

# Load environment variables from project root
project_root = Path(__file__).parent.parent
env_path = project_root / ".env"
load_dotenv(dotenv_path=env_path)

# Add project root to path for imports
sys.path.insert(0, str(project_root))

from app.core.config import settings


async def test_db_connection():
    """Test database connection"""
    print(f"Testing database connection to: {settings.database_url.split('@')[1] if '@' in settings.database_url else 'hidden'}")
    
    try:
        engine = create_async_engine(
            settings.database_url,
            echo=False,
        )
        
        async with engine.connect() as conn:
            from sqlalchemy import text
            result = await conn.execute(text("SELECT 1"))
            await result.fetchone()
            print("✅ Database connection successful!")
            return True
            
    except Exception as e:
        print(f"❌ Database connection failed: {str(e)}")
        return False
    finally:
        await engine.dispose()


if __name__ == "__main__":
    print("=" * 50)
    print("SBTech Backend - Database Connection Test")
    print("=" * 50)
    
    try:
        result = asyncio.run(test_db_connection())
        sys.exit(0 if result else 1)
    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)

