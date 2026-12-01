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
            current_digits INTEGER NOT NULL DEFAULT 3,
            best_accuracy REAL NOT NULL DEFAULT 0.0,
            best_avg_probes REAL NOT NULL DEFAULT 128.0,
            total_cycles INTEGER NOT NULL DEFAULT 0,
            api_calls_made INTEGER NOT NULL DEFAULT 0,
            api_calls_saved INTEGER NOT NULL DEFAULT 0
        );
        INSERT OR IGNORE INTO lab_state (id, current_digits) VALUES (1, 3);

        CREATE TABLE IF NOT EXISTS cycle_runs (
            cycle_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            digits INTEGER,
            unique_test_n INTEGER,
            ml_r2 REAL,
            blind_acc REAL,
            ml_acc REAL,
            ml_lift_acc REAL,
            blind_probes REAL,
            ml_probes REAL,
            method_breakdown TEXT,
            used_gemini INTEGER,
            code_promoted INTEGER,
            escalated INTEGER,
            summary TEXT
        );

        CREATE TABLE IF NOT EXISTS blind_audit_logs (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            cycle_id INTEGER,
            phase TEXT,              -- 'OPEN_BOOK_TRAIN' or 'BLIND_PRACTICE' or 'BLIND_FINAL_TEST'
            digits INTEGER,
            e INTEGER,
            n INTEGER,
            c INTEGER,
            ml_hint_summary TEXT,
            method_used TEXT,
            probes_used INTEGER,
            recovered_m INTEGER,
            recovered_d INTEGER,
            vault_hash TEXT,
            unsealed_p INTEGER,
            unsealed_q INTEGER,
            unsealed_d INTEGER,
            unsealed_m INTEGER,
            verified_match INTEGER
        );

        CREATE TABLE IF NOT EXISTS user_decrypt_runs (
            test_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            mode TEXT,               -- 'USER_MESSAGE_VAULT' or 'EXTERNAL_PUBLIC_ONLY'
            digits_limit INTEGER,
            input_desc TEXT,
            e INTEGER,
            n INTEGER,
            c INTEGER,
            ml_hint_summary TEXT,
            method_used TEXT,
            probes_used INTEGER,
            recovered_m INTEGER,
            decoded_text TEXT,
            recovered_d INTEGER,
            vault_hash TEXT,
            unsealed_d INTEGER,
            unsealed_m INTEGER,
            verified INTEGER
        );

        CREATE TABLE IF NOT EXISTS hypothesis_ledger (
            hyp_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            digits INTEGER,
            source TEXT,
            title TEXT,
            formula_or_rule TEXT,
            practice_gain REAL,
            test_gain REAL,
            verified INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS api_ledger (
            call_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            digits INTEGER,
            model TEXT,
            input_tokens INTEGER,
            thought_tokens INTEGER,
            cached_tokens INTEGER,
            output_tokens INTEGER,
            total_tokens INTEGER,
            promoted INTEGER,
            rationale TEXT,
            diff_text TEXT
        );

        CREATE TABLE IF NOT EXISTS failure_forensics (
            fail_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            cycle_id INTEGER,
            digits INTEGER,
            e INTEGER,
            n INTEGER,
            c INTEGER,
            true_p INTEGER,
            true_q INTEGER,
            true_ratio REAL,
            pred_ratio_q50 REAL,
            probes_used INTEGER,
            reason TEXT
        );
        """)
        cols = {r["name"] for r in conn.execute("PRAGMA table_info(lab_state)").fetchall()}
        for col, default in [
            ("best_avg_probes", "128.0"),
            ("total_cycles", "0"),
            ("api_calls_made", "0"),
            ("api_calls_saved", "0"),
        ]:
            if col not in cols:
                conn.execute(f"ALTER TABLE lab_state ADD COLUMN {col} REAL NOT NULL DEFAULT {default}")


def get_state() -> dict:
    with get_conn() as conn:
        return dict(conn.execute("SELECT * FROM lab_state WHERE id = 1").fetchone())


def update_state(**kwargs):
    cols = ", ".join(f"{k} = ?" for k in kwargs)
    with get_conn() as conn:
        conn.execute(f"UPDATE lab_state SET {cols} WHERE id = 1", list(kwargs.values()))
