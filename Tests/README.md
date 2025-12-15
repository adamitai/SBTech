# Tests

Test suite for SBTech Global Partner Portal Backend.

## Test Files

- `test_server.py` - Tests server startup and basic endpoints
- `test_db_connection.py` - Tests database connection
- `test_db_with_env.py` - Tests database connection using .env file
- `test_full_stack.py` - Comprehensive test of server + database
- `verify_db_connection.sh` - Quick script to verify database connection

## Running Tests

All tests automatically load the `.env` file from the project root.

### Run individual tests:

```bash
# From project root
python3 Tests/test_server.py
python3 Tests/test_db_with_env.py
python3 Tests/test_full_stack.py
```

### Run database connection verification:

```bash
# From project root
./Tests/verify_db_connection.sh
```

## Environment Variables

Tests require the following in `.env` file (project root):

```env
DATABASE_URL=postgresql+asyncpg://user:password@host:port/dbname
SECRET_KEY=your-secret-key
CORS_ORIGINS=http://localhost:3000,https://base44.com
API_PREFIX=/api
LOG_LEVEL=INFO
```

## Test Results

- ✅ Server endpoints work correctly
- ✅ Authentication is enforced
- ✅ Database connection can be tested
- ✅ Full stack integration can be verified



