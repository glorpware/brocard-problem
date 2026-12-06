BEGIN TRANSACTION;
CREATE TABLE claims (
    id TEXT PRIMARY KEY,
    position INTEGER NOT NULL,
    title TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('formalized', 'published', 'derived', 'computed', 'heuristic', 'conjecture', 'refuted', 'blocked')),
    statement TEXT NOT NULL DEFAULT '',
    branch TEXT,
    lean_file TEXT,
    lean_decl TEXT,
    lean_state TEXT CHECK (lean_state IN ('draft', 'built')),
    reason TEXT,
    response INTEGER NOT NULL
);
CREATE TABLE computations (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    range_checked TEXT NOT NULL,
    method_a TEXT NOT NULL,
    method_b TEXT NOT NULL,
    results TEXT NOT NULL DEFAULT '',
    computed_on TEXT NOT NULL
);
CREATE TABLE dependencies (
    claim_id TEXT NOT NULL REFERENCES claims (id),
    depends_on TEXT NOT NULL REFERENCES claims (id),
    PRIMARY KEY (claim_id, depends_on)
);
CREATE TABLE meta (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);
INSERT INTO "meta" VALUES('format_version','1');
CREATE TABLE reviews (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    kind TEXT NOT NULL CHECK (kind IN ('hostile-referee')),
    outcome TEXT NOT NULL CHECK (outcome IN ('passed', 'failed')),
    reviewer TEXT NOT NULL,
    reviewed_on TEXT NOT NULL,
    note TEXT NOT NULL DEFAULT ''
);
CREATE TABLE sources (
    id INTEGER PRIMARY KEY,
    claim_id TEXT NOT NULL REFERENCES claims (id),
    kind TEXT NOT NULL CHECK (kind IN ('paper', 'conversation', 'script', 'dataset', 'web')),
    citation TEXT NOT NULL,
    locator TEXT NOT NULL DEFAULT '',
    opened INTEGER NOT NULL DEFAULT 0 CHECK (opened IN (0, 1))
);
COMMIT;
