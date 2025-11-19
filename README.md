# SBTech Global Partner Portal Backend

Backend API for SBTech Global's Partner Portal built with FastAPI, SQLAlchemy, and Supabase Postgres.

## Features

- **CRUD Operations**: Full CRUD support for all entities (Partners, Companies, Matches, Insights, People, Interactions, Conferences, Conference Targets)
- **Partner Feed**: Recommended companies endpoint with fit scoring
- **AI Insights**: Placeholder for AI-generated insights
- **Meeting Recap**: Endpoint for ingesting and processing meeting recaps
- **Fit Score Calculation**: Automated scoring between partners and companies
- **CORS Enabled**: Configured for Base44 frontend

## Tech Stack

- Python 3.11+
- FastAPI
- SQLAlchemy (async)
- PostgreSQL (Supabase)
- pgvector (for embeddings)
- Docker & Docker Compose

## Local Development

### Prerequisites

- Python 3.11+
- Docker and Docker Compose (optional)
- Supabase account (or local PostgreSQL with pgvector)

### Setup

1. **Clone the repository** (if applicable)

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**:
   ```bash
   cp env/example.env .env
   # Edit .env with your database credentials
   ```

5. **Database Setup**:
   
   If using Supabase:
   - Get your connection string from Supabase dashboard
   - Update `DATABASE_URL` in `.env`
   - Run the SQL schema from the project documentation in Supabase SQL editor
   
   If using local PostgreSQL:
   ```bash
   docker-compose up -d db
   # Then run the SQL schema in your local database
   ```

6. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

   Or with Docker Compose:
   ```bash
   docker-compose up
   ```

7. **Access the API**:
   - API: http://localhost:8000
   - API Docs: http://localhost:8000/docs
   - ReDoc: http://localhost:8000/redoc

## Database Schema

The database schema includes:
- Partners
- Companies
- Partner-Company Matches
- Insights (Analyst & AI)
- People
- Interactions
- Conferences
- Conference Targets
- Company Embeddings (pgvector)

See the SQL schema in the project documentation for full table definitions.

## API Endpoints

All endpoints are prefixed with `/api/v1`:

- `GET /api/v1/partners` - List partners
- `GET /api/v1/partners/{id}` - Get partner
- `POST /api/v1/partners` - Create partner
- `PUT /api/v1/partners/{id}` - Update partner
- `DELETE /api/v1/partners/{id}` - Delete partner

Similar endpoints exist for:
- `/companies`
- `/matches`
- `/matches/partner/{id}/feed` - Partner feed (recommended companies)
- `/insights`
- `/insights/generate-ai/{company_id}` - Generate AI insight
- `/people`
- `/interactions`
- `/interactions/meeting-recap` - Ingest meeting recap
- `/conferences`
- `/conference-targets`

## Deployment to Render

### Prerequisites

1. Render account
2. Supabase database (or Render PostgreSQL with pgvector)

### Steps

1. **Create a new Web Service on Render**:
   - Connect your GitHub repository
   - Select "Docker" as the environment
   - Or use "Python" and set build command: `pip install -r requirements.txt`
   - Set start command: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`

2. **Configure Environment Variables**:
   In Render dashboard, add these environment variables:
   ```
   DATABASE_URL=postgresql+asyncpg://user:password@host:5432/dbname
   CORS_ORIGINS=https://your-frontend-domain.com
   API_V1_PREFIX=/api/v1
   HUBSPOT_API_KEY=your-key (optional)
   MEETING_AI_API_KEY=your-key (optional)
   ```

3. **Database Setup**:
   - If using Supabase: Run the SQL schema in Supabase SQL editor
   - If using Render PostgreSQL: Enable pgvector extension and run schema

4. **Deploy**:
   - Render will automatically deploy on push to main branch
   - Check logs for any issues

### Render-Specific Notes

- Render provides a `$PORT` environment variable - use it in your start command
- For Supabase, use the connection pooler URL for better performance
- Enable "Auto-Deploy" for automatic deployments on git push

## Development Notes

- All database operations use async SQLAlchemy
- Models use UUID primary keys
- CORS is configured for Base44 frontend
- Placeholder services (HubSpot, Meeting AI) need actual implementation
- Embedding service requires OpenAI or similar API integration

## Testing

Create tests in the `Tests/` directory (structure to be added).

## License

Proprietary - SBTech Global

