import sqlite3
from pathlib import Path

DB_PATH = Path("data/rsa_lab.db")


def get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def _ensure_columns(conn: sqlite3.Connection, table: str, columns: dict[str, str]) -> None:
    existing = {r["name"] for r in conn.execute(f"PRAGMA table_info({table})").fetchall()}
    for col, col_def in columns.items():
        if col not in existing:
            conn.execute(f"ALTER TABLE {table} ADD COLUMN {col} {col_def}")


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript("""
        CREATE TABLE IF NOT EXISTS lab_state (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            current_bits INTEGER NOT NULL DEFAULT 6,
            current_digits INTEGER NOT NULL DEFAULT 2,
            best_accuracy REAL NOT NULL DEFAULT 0.0,
            best_avg_probes REAL NOT NULL DEFAULT 128.0,
            best_keys_per_sec REAL NOT NULL DEFAULT 0.0,
            total_cycles INTEGER NOT NULL DEFAULT 0,
            api_calls_made INTEGER NOT NULL DEFAULT 0,
            api_calls_saved INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS cycle_runs (
            cycle_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            bits INTEGER DEFAULT 6,
            digits INTEGER DEFAULT 2,
            unique_test_n INTEGER DEFAULT 0,
            ml_r2 REAL DEFAULT 0.0,
            blind_acc REAL DEFAULT 0.0,
            ml_acc REAL DEFAULT 0.0,
            ml_lift_acc REAL DEFAULT 0.0,
            blind_probes REAL DEFAULT 128.0,
            ml_probes REAL DEFAULT 128.0,
            keys_per_sec REAL DEFAULT 0.0,
            eliminated_pct REAL DEFAULT 0.0,
            bit_accuracy_map TEXT DEFAULT '{}',
            method_breakdown TEXT DEFAULT '{}',
            used_gemini INTEGER DEFAULT 0,
            code_promoted INTEGER DEFAULT 0,
            escalated INTEGER DEFAULT 0,
            summary TEXT DEFAULT ''
        );

        CREATE TABLE IF NOT EXISTS prime_elimination_table (
            elim_id INTEGER PRIMARY KEY AUTOINCREMENT,
            n_mod_30 INTEGER NOT NULL,
            e_val INTEGER NOT NULL,
            c_jacobi INTEGER NOT NULL,
            p_mod_30 INTEGER NOT NULL,
            q_mod_30 INTEGER NOT NULL,
            sample_n INTEGER,
            sample_c INTEGER,
            sample_p INTEGER,
            sample_q INTEGER,
            crossed_off_pct REAL NOT NULL DEFAULT 0.0,
            hits INTEGER NOT NULL DEFAULT 1,
            last_bits INTEGER NOT NULL DEFAULT 6,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(n_mod_30, e_val, c_jacobi, p_mod_30, q_mod_30)
        );

        CREATE TABLE IF NOT EXISTS evolved_equations (
            eq_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            bits INTEGER NOT NULL,
            source TEXT NOT NULL,
            target_name TEXT NOT NULL,
            expression TEXT NOT NULL,
            train_score REAL NOT NULL DEFAULT 0.0,
            test_score REAL NOT NULL DEFAULT 0.0,
            verified INTEGER NOT NULL DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS blind_audit_logs (
            audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            cycle_id INTEGER,
            phase TEXT,
            bits INTEGER DEFAULT 6,
            digits INTEGER DEFAULT 2,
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
            mode TEXT,
            bits_limit INTEGER DEFAULT 6,
            digits_limit INTEGER DEFAULT 2,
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
            bits INTEGER DEFAULT 6,
            digits INTEGER DEFAULT 2,
            source TEXT,
            title TEXT,
            formula_or_rule TEXT,
            practice_gain REAL DEFAULT 0.0,
            test_gain REAL DEFAULT 0.0,
            verified INTEGER DEFAULT 0
        );

        CREATE TABLE IF NOT EXISTS api_ledger (
            call_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            bits INTEGER DEFAULT 6,
            digits INTEGER DEFAULT 2,
            model TEXT,
            input_tokens INTEGER DEFAULT 0,
            thought_tokens INTEGER DEFAULT 0,
            cached_tokens INTEGER DEFAULT 0,
            output_tokens INTEGER DEFAULT 0,
            total_tokens INTEGER DEFAULT 0,
            promoted INTEGER DEFAULT 0,
            rationale TEXT DEFAULT '',
            diff_text TEXT DEFAULT ''
        );

        CREATE TABLE IF NOT EXISTS failure_forensics (
            fail_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            cycle_id INTEGER,
            bits INTEGER DEFAULT 6,
            digits INTEGER DEFAULT 2,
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

        # 1. Run migrations FIRST so older rsa_lab.db tables gain all v3 columns
        _ensure_columns(conn, "lab_state", {
            "current_bits": "INTEGER NOT NULL DEFAULT 6",
            "current_digits": "INTEGER NOT NULL DEFAULT 2",
            "best_accuracy": "REAL NOT NULL DEFAULT 0.0",
            "best_avg_probes": "REAL NOT NULL DEFAULT 128.0",
            "best_keys_per_sec": "REAL NOT NULL DEFAULT 0.0",
            "total_cycles": "INTEGER NOT NULL DEFAULT 0",
            "api_calls_made": "INTEGER NOT NULL DEFAULT 0",
            "api_calls_saved": "INTEGER NOT NULL DEFAULT 0",
        })
        _ensure_columns(conn, "cycle_runs", {
            "bits": "INTEGER DEFAULT 6",
            "keys_per_sec": "REAL DEFAULT 0.0",
            "eliminated_pct": "REAL DEFAULT 0.0",
            "bit_accuracy_map": "TEXT DEFAULT '{}'",
        })
        _ensure_columns(conn, "blind_audit_logs", {"bits": "INTEGER DEFAULT 6"})
        _ensure_columns(conn, "user_decrypt_runs", {"bits_limit": "INTEGER DEFAULT 6"})
        _ensure_columns(conn, "hypothesis_ledger", {"bits": "INTEGER DEFAULT 6"})
        _ensure_columns(conn, "api_ledger", {"bits": "INTEGER DEFAULT 6"})
        _ensure_columns(conn, "failure_forensics", {"bits": "INTEGER DEFAULT 6"})

        # 2. Seed initial state row ONLY AFTER columns are guaranteed to exist
        conn.execute(
            "INSERT OR IGNORE INTO lab_state (id, current_bits, current_digits) VALUES (1, 6, 2)"
        )


def get_state() -> dict:
    with get_conn() as conn:
        return dict(conn.execute("SELECT * FROM lab_state WHERE id = 1").fetchone())


def update_state(**kwargs) -> None:
    cols = ", ".join(f"{k} = ?" for k in kwargs)
    with get_conn() as conn:
        conn.execute(f"UPDATE lab_state SET {cols} WHERE id = 1", list(kwargs.values()))


def record_prime_elimination_batch(rows: list[dict]) -> None:
    """Upserts observed (n mod 30, e, Jacobi remainder) -> (p mod 30, q mod 30) mappings."""
    if not rows:
        return
    with get_conn() as conn:
        conn.executemany(
            """
            INSERT INTO prime_elimination_table
                (n_mod_30, e_val, c_jacobi, p_mod_30, q_mod_30, sample_n, sample_c, sample_p, sample_q, crossed_off_pct, hits, last_bits)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1, ?)
            ON CONFLICT(n_mod_30, e_val, c_jacobi, p_mod_30, q_mod_30) DO UPDATE SET
                hits = hits + 1,
                sample_n = excluded.sample_n,
                sample_c = excluded.sample_c,
                sample_p = excluded.sample_p,
                sample_q = excluded.sample_q,
                crossed_off_pct = (crossed_off_pct + excluded.crossed_off_pct) * 0.5,
                last_bits = MAX(last_bits, excluded.last_bits),
                updated_at = CURRENT_TIMESTAMP
            """,
            [
                (
                    r["n_mod_30"], r["e_val"], r["c_jacobi"],
                    r["p_mod_30"], r["q_mod_30"],
                    r["sample_n"], r["sample_c"], r["sample_p"], r["sample_q"],
                    r["crossed_off_pct"], r["last_bits"],
                )
                for r in rows
            ],
        )


def get_prime_elimination_priors(n_mod_30: int, e_val: int, c_jacobi: int) -> list[dict]:
    """Queries the accumulated elimination DB for ranked prime-pair residue buckets."""
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT p_mod_30, q_mod_30, hits, crossed_off_pct
            FROM prime_elimination_table
            WHERE n_mod_30 = ? AND e_val = ? AND c_jacobi = ?
            ORDER BY hits DESC
            LIMIT 8
            """,
            (n_mod_30, e_val, c_jacobi),
        ).fetchall()
        if not rows:
            rows = conn.execute(
                """
                SELECT p_mod_30, q_mod_30, SUM(hits) AS hits, AVG(crossed_off_pct) AS crossed_off_pct
                FROM prime_elimination_table
                WHERE n_mod_30 = ?
                GROUP BY p_mod_30, q_mod_30
                ORDER BY hits DESC
                LIMIT 8
                """,
                (n_mod_30,),
            ).fetchall()
    return [dict(r) for r in rows]


def save_evolved_equation(
    bits: int,
    source: str,
    target_name: str,
    expression: str,
    train_score: float,
    test_score: float,
    verified: int,
) -> None:
    with get_conn() as conn:
        conn.execute(
            """
            INSERT INTO evolved_equations (bits, source, target_name, expression, train_score, test_score, verified)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            (bits, source, target_name, expression, train_score, test_score, verified),
        )


def get_top_evolved_equations(limit: int = 10) -> list[dict]:
    with get_conn() as conn:
        rows = conn.execute(
            "SELECT * FROM evolved_equations ORDER BY verified DESC, test_score DESC, eq_id DESC LIMIT ?",
            (limit,),
        ).fetchall()
    return [dict(r) for r in rows]
