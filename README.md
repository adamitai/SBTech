# SBTech Global Partner Portal Backend

Backend API for SBTech Global's Partner Portal built with FastAPI, SQLAlchemy, and Supabase Postgres.

## Features

- **CRUD Operations**: Full CRUD support for all entities (Partners, Companies, Matches, Insights, People, Interactions, Conferences)
- **JWT Authentication**: Role-based access control (admin, analyst, partner)
- **Pagination & Filtering**: All list endpoints support pagination and search
- **Role-Based Access**: 
  - Admin: Full access to all endpoints
  - Analyst: Read access to all data
  - Partner: Access only to their linked data
- **Alembic Migrations**: Database schema versioning
- **CORS Enabled**: Configured for Base44 frontend
- **Logging Middleware**: Request/response logging

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy (async)
- Alembic (migrations)
- PostgreSQL (Supabase)
- JWT Authentication
- Docker & Docker Compose

## Project Structure

```
/app
  /api              # API routers
    partners.py
    companies.py
    matches.py
    insights.py
    interactions.py
    conferences.py
    people.py
    auth.py
    dependencies.py  # Pagination and filtering utilities
  /core             # Core functionality
    config.py       # Settings and configuration
    security.py     # JWT and authentication
    database.py     # Database connection
  /models           # SQLAlchemy models
    partner.py
    company.py
    match.py
    insight.py
    person.py
    interaction.py
    conference.py
    user.py
  /schemas          # Pydantic schemas
    partner.py
    company.py
    match.py
    insight.py
    person.py
    interaction.py
    conference.py
    user.py
  main.py           # FastAPI application
alembic.ini         # Alembic configuration
requirements.txt
```

## Local Development

### Prerequisites

- Python 3.11+
- PostgreSQL (Supabase or local)

### Setup

1. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables**:
   ```bash
   cp env/example.env .env
   # Edit .env with your database credentials
   ```

   Required environment variables:
   ```env
   DATABASE_URL=postgresql+asyncpg://user:password@host:5432/dbname
   SECRET_KEY=your-secret-key-for-jwt
   CORS_ORIGINS=http://localhost:3000,https://base44.com
   ```

4. **Run database migrations**:
   ```bash
   alembic upgrade head
   ```

5. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access the API**:
   - API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc
   - Health Check: http://localhost:8000/health

## Database Migrations

### Create a new migration:
```bash
alembic revision --autogenerate -m "description of changes"
```

### Apply migrations:
```bash
alembic upgrade head
```

### Rollback migration:
```bash
alembic downgrade -1
```

## API Endpoints

All endpoints are prefixed with `/api`:

### Authentication
- `POST /api/auth/login` - Login and get JWT token
- `POST /api/auth/register` - Register new user
- `GET /api/auth/me` - Get current user info

### Partners
- `GET /api/partners` - List partners (with pagination/filtering)
- `GET /api/partners/me` - Get current user's partner (partner role)
- `GET /api/partners/{id}` - Get partner
- `POST /api/partners` - Create partner (admin only)
- `PUT /api/partners/{id}` - Update partner (admin only)
- `DELETE /api/partners/{id}` - Delete partner (admin only)

Similar endpoints exist for:
- `/api/companies`
- `/api/matches`
- `/api/insights`
- `/api/people`
- `/api/interactions`
- `/api/conferences`

### Query Parameters

All list endpoints support:
- `skip` - Number of records to skip (default: 0)
- `limit` - Maximum records to return (default: 100, max: 1000)
- `search` - Search term for filtering
- `sort_by` - Field to sort by
- `sort_order` - Sort order (asc/desc)

Example:
```
GET /api/companies?skip=0&limit=20&search=biotech&sort_by=name&sort_order=asc
```

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. Include the token in the Authorization header:

```
Authorization: Bearer <your-token>
```

### Roles

- **admin**: Full access to all endpoints
- **analyst**: Read access to all data, can update matches/interactions
- **partner**: Access only to their linked partner data

## Deployment to Render

### Prerequisites

1. Render account
2. Supabase database

### Steps

1. **Create a new Web Service on Render**:
   - Connect your GitHub repository
   - Select "Python" environment
   - Build command: `pip install -r requirements.txt`
   - Start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

2. **Configure Environment Variables**:
   ```
   DATABASE_URL=postgresql+asyncpg://user:password@host:5432/dbname
   SECRET_KEY=your-secret-key
   CORS_ORIGINS=https://your-frontend-domain.com
   API_PREFIX=/api
   LOG_LEVEL=INFO
   ```

3. **Database Setup**:
   - Run migrations: `alembic upgrade head`
   - Or run the SQL schema in Supabase SQL editor

4. **Deploy**:
   - Render will automatically deploy on push to main branch

## Development Notes

- All database operations use async SQLAlchemy
- Models use UUID primary keys
- JWT tokens expire after 30 minutes (configurable)
- CORS is configured for Base44 frontend
- All endpoints are async
- Pagination is implemented on all list endpoints
- Role-based access control is enforced on all endpoints

## Testing

Create tests in the `Tests/` directory (structure to be added).

## License

Proprietary - SBTech Global
