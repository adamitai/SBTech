#!/bin/bash
# Helper script to update Supabase DATABASE_URL in .env

cd "$(dirname "$0")/.." || exit 1

echo "=========================================="
echo "Supabase Database URL Setup"
echo "=========================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found!"
    exit 1
fi

echo "Current DATABASE_URL:"
grep "^DATABASE_URL=" .env | sed 's/:[^:@]*@/:***@/g' | head -1
echo ""

echo "To update with your Supabase connection string:"
echo ""
echo "1. Get your Supabase connection string from:"
echo "   Supabase Dashboard > Project Settings > Database"
echo ""
echo "2. The format should be:"
echo "   postgresql+asyncpg://postgres.[ref]:[password]@aws-0-[region].pooler.supabase.com:6543/postgres"
echo "   OR"
echo "   postgresql+asyncpg://postgres:[password]@db.[project-ref].supabase.co:5432/postgres"
echo ""
echo "3. Update the DATABASE_URL in .env file manually, or run:"
echo "   sed -i '' 's|^DATABASE_URL=.*|DATABASE_URL=your-supabase-url-here|' .env"
echo ""
echo "4. Then test the connection:"
echo "   python3 Tests/diagnose_connection.py"
echo ""



