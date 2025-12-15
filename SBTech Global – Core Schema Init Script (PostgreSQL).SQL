-- ============================================================
-- SBTech Global – Core Schema Init Script (PostgreSQL)
-- ============================================================

-- 1) Optional: enable vector extension for embeddings
-- Comment this out if you don't have privileges or don't need it yet.
CREATE EXTENSION IF NOT EXISTS vector;

-- ============================================================
-- 2) ORGANIZATIONS
--    Partners, targets, investors, SBTech itself, etc.
-- ============================================================

CREATE TABLE organizations (
    id                  BIGSERIAL PRIMARY KEY,
    name                TEXT NOT NULL,
    type                TEXT NOT NULL, -- 'partner','target','investor','sbtech_internal','other'
    website             TEXT,
    hq_country          TEXT,
    segment             TEXT,          -- 'biotech','big pharma','imaging', etc.
    short_description   TEXT,
    tags                TEXT[] DEFAULT ARRAY[]::TEXT[],
    metadata            JSONB DEFAULT '{}'::JSONB,
    created_at          TIMESTAMPTZ DEFAULT now(),
    updated_at          TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_organizations_type        ON organizations(type);
CREATE INDEX idx_organizations_tags_gin    ON organizations USING GIN (tags);
CREATE INDEX idx_organizations_metadata_gin ON organizations USING GIN (metadata);

-- ============================================================
-- 3) PERSONS
--    Any human: SBTech, partner contacts, scientists, etc.
-- ============================================================

CREATE TABLE persons (
    id              BIGSERIAL PRIMARY KEY,
    full_name       TEXT NOT NULL,
    primary_email   TEXT,
    linkedin_url    TEXT,
    phone           TEXT,
    notes           TEXT,
    metadata        JSONB DEFAULT '{}'::JSONB,
    created_at      TIMESTAMPTZ DEFAULT now(),
    updated_at      TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_persons_email            ON persons(primary_email);
CREATE INDEX idx_persons_metadata_gin     ON persons USING GIN (metadata);

-- ============================================================
-- 4) USERS
--    System logins (SBTech staff, partner users, etc.)
-- ============================================================

CREATE TABLE users (
    id              BIGSERIAL PRIMARY KEY,
    email           TEXT UNIQUE NOT NULL,
    name            TEXT,
    role            TEXT NOT NULL,  -- 'sbtech_admin','sbtech_analyst','partner_user', etc.
    organization_id BIGINT REFERENCES organizations(id) ON DELETE SET NULL,
    person_id       BIGINT REFERENCES persons(id) ON DELETE SET NULL,
    password_hash   TEXT,           -- or external auth id
    metadata        JSONB DEFAULT '{}'::JSONB,
    created_at      TIMESTAMPTZ DEFAULT now(),
    updated_at      TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_users_org     ON users(organization_id);
CREATE INDEX idx_users_role    ON users(role);

-- ============================================================
-- 5) PERSON ↔ ORGANIZATION AFFILIATIONS
--    Where people work(ed) and in what capacity
-- ============================================================

CREATE TABLE person_organization_affiliations (
    id                BIGSERIAL PRIMARY KEY,
    person_id         BIGINT NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    organization_id   BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    title             TEXT,
    department        TEXT,
    is_primary        BOOLEAN DEFAULT FALSE,
    start_date        DATE,
    end_date          DATE,
    metadata          JSONB DEFAULT '{}'::JSONB,
    created_at        TIMESTAMPTZ DEFAULT now(),
    updated_at        TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_poa_person   ON person_organization_affiliations(person_id);
CREATE INDEX idx_poa_org      ON person_organization_affiliations(organization_id);
CREATE INDEX idx_poa_primary  ON person_organization_affiliations(is_primary);

-- ============================================================
-- 6) RELATIONSHIP GRAPH
--    Who knows whom, relationship type & strength
-- ============================================================

CREATE TABLE person_relationships (
    id                BIGSERIAL PRIMARY KEY,
    from_person_id    BIGINT NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    to_person_id      BIGINT NOT NULL REFERENCES persons(id) ON DELETE CASCADE,
    relationship_type TEXT NOT NULL,   -- 'colleague','friend','advisor','investor',...
    strength_score    INTEGER,         -- e.g. 0–100
    direction         TEXT DEFAULT 'mutual',  -- 'mutual','from','to'
    source            TEXT,            -- 'manual','linkedin','crm','email','ai_inferred',...
    owner_user_id     BIGINT REFERENCES users(id) ON DELETE SET NULL,
    last_contact_at   TIMESTAMPTZ,
    notes             TEXT,
    created_at        TIMESTAMPTZ DEFAULT now(),
    updated_at        TIMESTAMPTZ DEFAULT now(),
    CONSTRAINT relationships_no_self CHECK (from_person_id <> to_person_id)
);

CREATE INDEX idx_rel_from     ON person_relationships(from_person_id);
CREATE INDEX idx_rel_to       ON person_relationships(to_person_id);
CREATE INDEX idx_rel_owner    ON person_relationships(owner_user_id);

-- ============================================================
-- 7) ORGANIZATION PROFILES
--    Canonical description per org, for AI & UI
-- ============================================================

CREATE TABLE organization_profiles (
    id                    BIGSERIAL PRIMARY KEY,
    organization_id       BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    value_prop_text       TEXT,          -- narrative profile for AI & display
    tech_focus            TEXT,          -- e.g. 'NLRP3 inflammasome','lncRNA fibrosis'
    indication_area       TEXT,          -- e.g. 'Inflammatory CVD'
    stage                 TEXT,          -- 'preclinical','Phase 1','Phase 2','Phase 3','commercial'
    therapeutic_modality  TEXT,          -- 'siRNA','gene editing','biologic','small molecule',...
    tags                  TEXT[] DEFAULT ARRAY[]::TEXT[],
    metadata              JSONB DEFAULT '{}'::JSONB,
    created_at            TIMESTAMPTZ DEFAULT now(),
    updated_at            TIMESTAMPTZ DEFAULT now()
);

CREATE UNIQUE INDEX idx_org_profiles_org     ON organization_profiles(organization_id);
CREATE INDEX idx_org_profiles_tags_gin       ON organization_profiles USING GIN (tags);
CREATE INDEX idx_org_profiles_stage          ON organization_profiles(stage);

-- ============================================================
-- 8) SENTIMENT PER PARTNER → TARGET
--    AI + human views on fit
-- ============================================================

CREATE TABLE organization_sentiments (
    id                BIGSERIAL PRIMARY KEY,
    partner_org_id    BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    target_org_id     BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    source_type       TEXT NOT NULL,   -- 'ai','sbtech_user'
    source_user_id    BIGINT REFERENCES users(id) ON DELETE SET NULL,
    sentiment_score   NUMERIC,         -- -1.0..1.0 or 0..1, your choice
    fit_tags          TEXT[] DEFAULT ARRAY[]::TEXT[],
    summary           TEXT,            -- short
    full_rationale    TEXT,            -- long explanation from AI or analyst
    created_at        TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_sentiment_partner        ON organization_sentiments(partner_org_id);
CREATE INDEX idx_sentiment_target         ON organization_sentiments(target_org_id);
CREATE INDEX idx_sentiment_source_user    ON organization_sentiments(source_user_id);
CREATE INDEX idx_sentiment_fit_tags_gin   ON organization_sentiments USING GIN (fit_tags);

-- ============================================================
-- 9) OPPORTUNITIES (PIPELINE)
--    Deals / opportunities between orgs
-- ============================================================

CREATE TABLE opportunities (
    id                  BIGSERIAL PRIMARY KEY,
    from_org_id         BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    to_org_id           BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    created_by_user_id  BIGINT REFERENCES users(id) ON DELETE SET NULL,
    status              TEXT NOT NULL DEFAULT 'idea',  -- 'idea','intro_sent','under_discussion','term_sheet','won','lost'
    stage_reason        TEXT,             -- why it is here / why lost
    potential_value_usd NUMERIC,          -- optional estimate
    metadata            JSONB DEFAULT '{}'::JSONB,
    created_at          TIMESTAMPTZ DEFAULT now(),
    updated_at          TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_opportunities_from_org   ON opportunities(from_org_id);
CREATE INDEX idx_opportunities_to_org     ON opportunities(to_org_id);
CREATE INDEX idx_opportunities_status     ON opportunities(status);

-- Notes on opportunities (meetings, updates, etc.)
CREATE TABLE opportunity_notes (
    id                  BIGSERIAL PRIMARY KEY,
    opportunity_id      BIGINT NOT NULL REFERENCES opportunities(id) ON DELETE CASCADE,
    author_user_id      BIGINT REFERENCES users(id) ON DELETE SET NULL,
    note_text           TEXT NOT NULL,
    metadata            JSONB DEFAULT '{}'::JSONB,
    created_at          TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_opp_notes_opp     ON opportunity_notes(opportunity_id);
CREATE INDEX idx_opp_notes_author  ON opportunity_notes(author_user_id);

-- ============================================================
-- 10) EMBEDDINGS
--     For “companies like this” & partner preference profiles
-- ============================================================

-- Per-organization embeddings (for similarity search)
CREATE TABLE organization_embeddings (
    id                BIGSERIAL PRIMARY KEY,
    organization_id   BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    source            TEXT NOT NULL,   -- 'profile_v1','manual', etc.
    embedding         vector(1536),    -- adjust dimension to your embedding model
    created_at        TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_org_embeddings_org ON organization_embeddings(organization_id);

-- Using ivfflat for fast vector search (requires ANALYZE and some data to be tuned)
CREATE INDEX idx_org_embeddings_vec ON organization_embeddings USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);

-- Partner preference embeddings (optional but powerful)
CREATE TABLE partner_preference_embeddings (
    id                BIGSERIAL PRIMARY KEY,
    partner_org_id    BIGINT NOT NULL REFERENCES organizations(id) ON DELETE CASCADE,
    source            TEXT NOT NULL,   -- e.g. 'sanofi_cv_brief_v1'
    embedding         vector(1536),
    source_notes      TEXT,
    created_at        TIMESTAMPTZ DEFAULT now()
);

CREATE INDEX idx_partner_pref_partner   ON partner_preference_embeddings(partner_org_id);
CREATE INDEX idx_partner_pref_vec       ON partner_preference_embeddings USING ivfflat (embedding vector_cosine_ops)
    WITH (lists = 100);

-- ============================================================
-- END OF INIT SCRIPT
-- ============================================================