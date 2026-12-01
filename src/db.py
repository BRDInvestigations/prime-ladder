import sqlite3
from pathlib import Path

DB_PATH = Path("data/rsa_lab.db")

def get_conn():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS lab_state (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            current_digits INTEGER NOT NULL DEFAULT 2,
            best_accuracy REAL NOT NULL DEFAULT 0.0,
            best_avg_ms REAL NOT NULL DEFAULT 999999.0,
            total_runs INTEGER NOT NULL DEFAULT 0
        );
        INSERT OR IGNORE INTO lab_state (id, current_digits) VALUES (1, 2);

        CREATE TABLE IF NOT EXISTS runs (
            run_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            digits INTEGER,
            ml_feature_score REAL,
            solver_accuracy REAL,
            avg_solve_ms REAL,
            used_gemini INTEGER,
            code_promoted INTEGER,
            escalated INTEGER,
            summary TEXT
        );

        CREATE TABLE IF NOT EXISTS patterns (
            pattern_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            digits INTEGER,
            source TEXT,          -- 'python_ml' or 'gemini_hydrogen'
            title TEXT,
            formula_or_rule TEXT,
            importance REAL,
            verified INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS solver_versions (
            version_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            digits INTEGER,
            accuracy REAL,
            avg_solve_ms REAL,
            promoted INTEGER,
            rationale TEXT,
            code TEXT
        );
        """)

def get_state():
    with get_conn() as conn:
        return dict(conn.execute("SELECT * FROM lab_state WHERE id = 1").fetchone())

def update_state(**kwargs):
    cols = ", ".join(f"{k} = ?" for k in kwargs)
    with get_conn() as conn:
        conn.execute(f"UPDATE lab_state SET {cols} WHERE id = 1", list(kwargs.values()))
