-- ============================================================
-- SBTech / Sanofi CV Strategy – Data Seed Script
-- Idempotent-ish: uses INSERT...SELECT...WHERE NOT EXISTS
-- ============================================================

-- =========================
-- 1) CORE ORGANIZATIONS
-- =========================

-- SBTech Global (internal)
INSERT INTO organizations (name, type, website, hq_country, segment, short_description, tags)
SELECT
  'SBTech Global',
  'sbtech_internal',
  'https://sbtechglobal.com',
  'Israel',
  'advisory',
  'Strategic innovation sourcing and evaluation across cardiovascular and immunology domains.',
  ARRAY['internal','advisory','innovation','cardiovascular']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'SBTech Global'
);

-- Sanofi – Cardiovascular Strategy (partner context)
INSERT INTO organizations (name, type, website, hq_country, segment, short_description, tags)
SELECT
  'Sanofi – Cardiovascular Strategy',
  'partner',
  'https://www.sanofi.com',
  'France',
  'pharma',
  'Sanofi cardiovascular and immunology leadership initiative exploring cardio-immunology and cardiometabolic innovation.',
  ARRAY['immunology','cardiovascular','pharma','strategic-partner']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Sanofi – Cardiovascular Strategy'
);

-- =========================
-- 2) LATE-STAGE / INFLAMMATORY CVD / LIPIDS
-- =========================

-- Olatec Therapeutics – NLRP3 inflammasome / IL-1 axis
INSERT INTO organizations (name, type, website, hq_country, segment, short_description, tags)
SELECT
  'Olatec Therapeutics',
  'target',
  NULL,
  NULL,
  'biotech',
  'Inflammasome-focused biotech developing agents targeting the IL-1 / NLRP3 pathway for inflammatory cardiovascular disease.',
  ARRAY['NLRP3','IL-1b','inflammasome','inflammation','CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Olatec Therapeutics'
);

-- AGEPHA Pharma – Colchicine CV
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'AGEPHA Pharma',
  'target',
  'pharma',
  'Company associated with colchicine use in cardiovascular inflammation and residual risk reduction.',
  ARRAY['colchicine','inflammation','CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'AGEPHA Pharma'
);

-- Novo Nordisk – IL-6 CV Axis Program
INSERT INTO organizations (name, type, website, hq_country, segment, short_description, tags)
SELECT
  'Novo Nordisk – IL-6 CV Program',
  'target',
  'https://www.novonordisk.com',
  'Denmark',
  'pharma',
  'Developer of anti-IL-6 monoclonal antibody approaches for inflammatory cardiovascular indications.',
  ARRAY['IL-6','mAb','inflammation','CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Novo Nordisk – IL-6 CV Program'
);

-- Novartis – IL-1β Axis CV Program
INSERT INTO organizations (name, type, website, hq_country, segment, short_description, tags)
SELECT
  'Novartis – IL-1β CV Program',
  'target',
  'https://www.novartis.com',
  'Switzerland',
  'pharma',
  'Leader in IL-1β pathway targeting for cardiovascular disease, including CANTOS-style residual inflammatory risk reduction.',
  ARRAY['IL-1b','inflammation','CVD','residual inflammatory risk']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Novartis – IL-1β CV Program'
);

-- Inflazome / Roche – NLRP3
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Inflazome – Roche NLRP3',
  'target',
  'biotech',
  'Inflammasome-focused programs associated with Roche, targeting NLRP3 in systemic inflammatory cardiovascular disease.',
  ARRAY['NLRP3','inflammasome','inflammation','CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Inflazome – Roche NLRP3'
);

-- PADLOCK (BMS – PAD4 neutrophil biology)
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Padlock (BMS PAD4)',
  'target',
  'biotech',
  'Neutrophil biology and PAD4-focused company acquired by BMS, relevant for NETs and inflammatory vascular disease.',
  ARRAY['PAD4','NETs','inflammation','CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Padlock (BMS PAD4)'
);

-- Jade Cardiometabolic
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Jade Cardiometabolic',
  'target',
  'biotech',
  'Experienced cardiometabolic team advancing a novel target with strong potential in dyslipidemia and triglyceride lowering.',
  ARRAY['cardiometabolic','lipids','triglycerides','CV']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Jade Cardiometabolic'
);

-- =========================
-- 3) IMMUNE PATHWAY MODULATION (FOCUS AREA #2)
-- =========================

-- Haya Therapeutics – lncRNA fibrosis
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Haya Therapeutics',
  'target',
  'biotech',
  'Company focused on lncRNA-targeted approaches to fibrosis and cardiometabolic remodeling.',
  ARRAY['lncRNA','fibrosis','cardiometabolic']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Haya Therapeutics'
);

-- Anavo Therapeutics – phosphatases
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Anavo Therapeutics',
  'target',
  'biotech',
  'Therapeutics platform centered on phosphatase modulation, applicable to immune and cardiometabolic signaling.',
  ARRAY['phosphatases','signaling','immunology']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Anavo Therapeutics'
);

-- Arvada Therapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Arvada Therapeutics',
  'target',
  'biotech',
  'Biotech leveraging novel immune mechanisms with potential relevance to vascular inflammation and cardiometabolic disease.',
  ARRAY['immunology','vascular-inflammation','early-stage']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Arvada Therapeutics'
);

-- Hinge Bio – multi-specifics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Hinge Bio',
  'target',
  'biotech',
  'Multi-specifics platform company enabling complex immune pathway modulation, with potential cardiovascular applications.',
  ARRAY['multi-specifics','immunology','platform']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Hinge Bio'
);

-- Tectonic Therapeutic – biologics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Tectonic Therapeutic',
  'target',
  'biotech',
  'Biologics-focused company developing next-generation immune pathway modulators, including GPCR-oriented modalities.',
  ARRAY['biologics','GPCR','immunology']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Tectonic Therapeutic'
);

-- Quell Therapeutics – Tregs
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Quell Therapeutics',
  'target',
  'biotech',
  'Cell therapy company engineering regulatory T cells (Tregs) for immune modulation with potential relevance in cardio-immunology.',
  ARRAY['Tregs','cell-therapy','immunology']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Quell Therapeutics'
);

-- =========================
-- 4) GENETIC PRECISION & EDITING (FOCUS AREA #3)
-- =========================

-- Editas Medicine
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Editas Medicine',
  'target',
  'gene therapy',
  'Gene-editing platform company with potential to address genetically-driven cardiovascular and cardiometabolic disorders.',
  ARRAY['gene-editing','CRISPR','genetic-CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Editas Medicine'
);

-- Affinia Therapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Affinia Therapeutics',
  'target',
  'gene therapy',
  'Gene therapy platform optimizing vectors and delivery for durable treatment in genetically-defined conditions, including cardiac.',
  ARRAY['gene-therapy','AAV','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Affinia Therapeutics'
);

-- Tenaya Therapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Tenaya Therapeutics',
  'target',
  'biotech',
  'Precision cardiomyopathy company developing genetic and targeted therapies for heart muscle diseases.',
  ARRAY['cardiomyopathy','genetic','heart-failure']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Tenaya Therapeutics'
);

-- Solid Biosciences
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Solid Biosciences',
  'target',
  'gene therapy',
  'Gene therapy company with expertise in muscle biology that can extend to cardiac genetic diseases.',
  ARRAY['gene-therapy','muscle','cardiac']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Solid Biosciences'
);

-- Lexeo Therapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Lexeo Therapeutics',
  'target',
  'biotech',
  'Company advancing genetic medicines targeting inherited cardiomyopathy and metabolic cardiac disorders.',
  ARRAY['genetic-medicine','cardiomyopathy','metabolic']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Lexeo Therapeutics'
);

-- AaviGen (Aavigen)
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Aavigen',
  'target',
  'gene therapy',
  'AAV-based gene therapy platform relevant for single-dose treatment of cardiac and cardiometabolic diseases.',
  ARRAY['AAV','gene-therapy','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Aavigen'
);

-- Thryv Therapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Thryv Therapeutics',
  'target',
  'biotech',
  'Therapeutics company associated with ion channel and cardiac electrophysiology targets relevant to inherited arrhythmia.',
  ARRAY['electrophysiology','arrhythmia','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Thryv Therapeutics'
);

-- Nuevocor
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Nuevocor',
  'target',
  'biotech',
  'Cardiomyopathy-focused company working on targeted therapies for structural heart diseases such as PKP2-related conditions.',
  ARRAY['cardiomyopathy','PKP2','structural-heart']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Nuevocor'
);

-- Rocket Pharmaceuticals
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Rocket Pharmaceuticals',
  'target',
  'gene therapy',
  'Genetic medicine company addressing rare diseases, including some with cardiac involvement relevant to cardiometabolic and structural heart disease.',
  ARRAY['gene-therapy','rare-disease','cardiac']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Rocket Pharmaceuticals'
);

-- Salubris Biotherapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Salubris Biotherapeutics',
  'target',
  'biotech',
  'Biotherapeutics company with programs in cardiometabolic and cardiovascular disease, including advanced biologics.',
  ARRAY['biotherapeutics','cardiometabolic','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Salubris Biotherapeutics'
);

-- =========================
-- 5) MICROBIOME & METABOLISM (FOCUS AREA #4)
-- =========================

-- Zehna Therapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Zehna Therapeutics',
  'target',
  'biotech',
  'Company targeting gut microbiota-derived metabolites driving vascular inflammation and cardiometabolic disease.',
  ARRAY['microbiome','metabolites','vascular-inflammation']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Zehna Therapeutics'
);

-- Imbria
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Imbria',
  'target',
  'biotech',
  'Metabolism-focused company developing agents that optimize cardiac energetics and function in cardiometabolic conditions.',
  ARRAY['metabolism','cardiac-energetics','cardiometabolic']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Imbria'
);

-- AnaCardio
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'AnaCardio',
  'target',
  'biotech',
  'Biotech developing novel therapeutics for heart failure and cardiometabolic diseases via metabolic modulation.',
  ARRAY['heart-failure','cardiometabolic','metabolism']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'AnaCardio'
);

-- Velakor Biotherapeutics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Velakor Biotherapeutics',
  'target',
  'biotech',
  'Therapeutics company addressing fibro-inflammatory and metabolic pathways relevant to cardiometabolic disease.',
  ARRAY['fibrosis','metabolic','cardiometabolic']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Velakor Biotherapeutics'
);

-- =========================
-- 6) IMAGING & DIGITAL BIOMARKERS (FOCUS AREA #5)
-- =========================

-- Caristo Diagnostics
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Caristo Diagnostics',
  'target',
  'imaging',
  'AI-enabled cardiovascular imaging company using perivascular fat signatures to detect inflammatory risk in ASCVD.',
  ARRAY['imaging','AI','perivascular-fat','risk-stratification','CVD']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Caristo Diagnostics'
);

-- Elucid Bio
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Elucid Bio',
  'target',
  'imaging',
  'AI-powered plaque characterization company quantifying plaque biology to enable precision cardiovascular therapy decisions.',
  ARRAY['plaque','AI','imaging','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Elucid Bio'
);

-- =========================
-- 7) TRANSLATIONAL ALLIANCES / ACADEMIC NETWORK (FOCUS AREA #6)
-- =========================

-- Brigham & Women's – Vascular Inflammation (Libby)
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Brigham and Women''s Hospital – Vascular Inflammation',
  'other',
  'academic',
  'Leading academic center with expertise in vascular inflammation and translational cardiovascular research.',
  ARRAY['academic','vascular-inflammation','translational']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Brigham and Women''s Hospital – Vascular Inflammation'
);

-- Mount Sinai – Imaging & Clinical Translation (Fuster)
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Mount Sinai – Imaging and Clinical Translation',
  'other',
  'academic',
  'Academic partner with strong cardiovascular imaging and clinical translation capabilities.',
  ARRAY['academic','imaging','clinical-translation','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Mount Sinai – Imaging and Clinical Translation'
);

-- Oxford – Perivascular Fat Imaging
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'Oxford – Perivascular Fat Imaging',
  'other',
  'academic',
  'Academic group pioneering perivascular fat-based imaging for inflammatory cardiovascular risk detection.',
  ARRAY['academic','perivascular-fat','imaging','cardio']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'Oxford – Perivascular Fat Imaging'
);

-- AHA Ventures – Cardio-metabolic Innovation Window
INSERT INTO organizations (name, type, segment, short_description, tags)
SELECT
  'AHA Ventures',
  'other',
  'venture',
  'Strategic investment arm providing early visibility into cardiometabolic start-ups and research consortia.',
  ARRAY['venture','cardiometabolic','innovation']
WHERE NOT EXISTS (
  SELECT 1 FROM organizations WHERE name = 'AHA Ventures'
);

-- ============================================================
-- 8) ORGANIZATION PROFILES (EXAMPLES FOR KEY COMPANIES)
--    You can extend similarly for the rest.
-- ============================================================

-- Helper: function-ish pattern via INSERT...SELECT
-- Olatec profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Olatec develops inflammasome / IL-1 pathway modulators aimed at reducing residual inflammatory cardiovascular risk with improved safety.',
    'NLRP3 / IL-1 inflammasome modulation',
    'Inflammatory cardiovascular disease',
    'phase 2/3',
    'small molecule / biologic',
    ARRAY['inflammasome','NLRP3','IL-1b','RIR','CVD']
FROM organizations o
WHERE o.name = 'Olatec Therapeutics'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Caristo Diagnostics profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Caristo uses CT-derived perivascular fat signatures and AI to detect coronary inflammation and stratify ASCVD patients by residual inflammatory risk.',
    'Perivascular fat inflammation imaging',
    'ASCVD / residual inflammatory risk',
    'commercial / late-stage',
    'AI-enabled imaging',
    ARRAY['imaging','AI','perivascular-fat','stratification','CVD']
FROM organizations o
WHERE o.name = 'Caristo Diagnostics'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Haya Therapeutics profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Haya develops lncRNA-targeted therapies to remodel fibrotic and cardiometabolic tissues, offering durable disease modification potential.',
    'lncRNA-targeted fibrosis',
    'Cardiometabolic fibrosis and remodeling',
    'early-stage',
    'RNA-based / nucleic acid',
    ARRAY['lncRNA','fibrosis','cardiometabolic']
FROM organizations o
WHERE o.name = 'Haya Therapeutics'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Quell Therapeutics profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Quell engineers regulatory T cells to reprogram immune responses, providing a potential cell-therapy route for cardio-immunology indications.',
    'Regulatory T cell (Treg) engineering',
    'Immune-mediated cardiovascular disease',
    'early-stage',
    'cell therapy',
    ARRAY['Tregs','cell-therapy','immunology']
FROM organizations o
WHERE o.name = 'Quell Therapeutics'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Tenaya profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Tenaya focuses on genetically-defined cardiomyopathies using precision therapies that directly target causal genetic defects in heart muscle.',
    'Genetic cardiomyopathy precision therapy',
    'Inherited and acquired cardiomyopathies',
    'clinical',
    'gene therapy / targeted biologic',
    ARRAY['cardiomyopathy','genetic','heart-failure']
FROM organizations o
WHERE o.name = 'Tenaya Therapeutics'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Zehna profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Zehna targets gut-derived metabolites that drive vascular inflammation, offering a microbiome-based path to modify cardiovascular risk.',
    'Microbiome metabolite modulation',
    'Vascular inflammation / cardiometabolic disease',
    'early-stage',
    'small molecule / microbiome-targeted',
    ARRAY['microbiome','metabolites','vascular-inflammation']
FROM organizations o
WHERE o.name = 'Zehna Therapeutics'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Elucid Bio profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Elucid quantifies plaque biology and composition using AI, enabling more precise selection of patients for cardiometabolic and anti-inflammatory interventions.',
    'AI plaque biology characterization',
    'Atherosclerotic cardiovascular disease',
    'commercial / late-stage',
    'AI-enabled imaging',
    ARRAY['plaque','AI','imaging','cardio']
FROM organizations o
WHERE o.name = 'Elucid Bio'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- Jade Cardiometabolic profile
INSERT INTO organization_profiles (
    organization_id, value_prop_text, tech_focus, indication_area, stage, therapeutic_modality, tags
)
SELECT
    o.id,
    'Jade Cardiometabolic is advancing novel cardiometabolic targets with strong triglyceride and lipid-lowering potential for high-risk vascular patients.',
    'Cardiometabolic lipid modulation',
    'Dyslipidemia and cardiometabolic risk',
    'pre-IND / early clinical',
    'small molecule / RNA-based (strategy-level)',
    ARRAY['cardiometabolic','lipids','triglycerides','CVD']
FROM organizations o
WHERE o.name = 'Jade Cardiometabolic'
  AND NOT EXISTS (
      SELECT 1 FROM organization_profiles op WHERE op.organization_id = o.id
  );

-- ============================================================
-- END OF DATA SEED SCRIPT
-- ============================================================