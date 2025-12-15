#!/bin/bash
# Quick script to verify database connection after updating .env

cd "$(dirname "$0")/.." || exit 1

echo "=========================================="
echo "Verifying Database Connection"
echo "=========================================="
echo ""

# Check if .env exists
if [ ! -f .env ]; then
    echo "❌ .env file not found in project root!"
    exit 1
fi

# Check if DATABASE_URL is set
if ! grep -q "^DATABASE_URL=" .env; then
    echo "❌ DATABASE_URL not found in .env"
    exit 1
fi

# Show masked URL
echo "DATABASE_URL format:"
grep "^DATABASE_URL=" .env | sed 's/:[^:@]*@/:***@/g' | head -1
echo ""

# Test connection
echo "Testing connection..."
python3 Tests/test_db_with_env.py

