import sqlite3
from pathlib import Path

DB_PATH = Path("data/rsa_lab.db")


def _sanitize_param(val):
    """Converts integers >= 63 bits to TEXT so SQLite never overflows up to 2048-bit+."""
    if isinstance(val, int) and not isinstance(val, bool) and val.bit_length() >= 63:
        return str(val)
    return val


def _sanitize_params(params):
    if isinstance(params, dict):
        return {k: _sanitize_param(v) for k, v in params.items()}
    if isinstance(params, (list, tuple)):
        return tuple(_sanitize_param(v) for v in params)
    return params


class BigIntSafeCursor(sqlite3.Cursor):
    def execute(self, sql, parameters=None):
        if parameters is None:
            return super().execute(sql)
        return super().execute(sql, _sanitize_params(parameters))

    def executemany(self, sql, seq_of_parameters):
        return super().executemany(sql, (_sanitize_params(p) for p in seq_of_parameters))


class BigIntSafeConnection(sqlite3.Connection):
    def cursor(self, factory=None):
        return super().cursor(factory or BigIntSafeCursor)

    def execute(self, sql, parameters=None):
        cur = self.cursor()
        return cur.execute(sql, parameters)

    def executemany(self, sql, seq_of_parameters):
        cur = self.cursor()
        return cur.executemany(sql, seq_of_parameters)


def get_conn() -> sqlite3.Connection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, factory=BigIntSafeConnection)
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
            api_calls_saved INTEGER NOT NULL DEFAULT 0,
            total_spend_usd REAL NOT NULL DEFAULT 0.0,
            total_spend_gbp REAL NOT NULL DEFAULT 0.0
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
            sample_n TEXT,
            sample_c TEXT,
            sample_p TEXT,
            sample_q TEXT,
            crossed_off_pct REAL NOT NULL DEFAULT 0.0,
            hits INTEGER NOT NULL DEFAULT 1,
            last_bits INTEGER NOT NULL DEFAULT 6,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(n_mod_30, e_val, c_jacobi, p_mod_30, q_mod_30)
        );

        CREATE TABLE IF NOT EXISTS prime_atlas_mod210 (
            atlas_id INTEGER PRIMARY KEY AUTOINCREMENT,
            n_mod_210 INTEGER NOT NULL,
            e_val INTEGER NOT NULL,
            c_jacobi INTEGER NOT NULL,
            p_mod_210 INTEGER NOT NULL,
            q_mod_210 INTEGER NOT NULL,
            crossed_off_pct REAL NOT NULL DEFAULT 0.0,
            hits INTEGER NOT NULL DEFAULT 1,
            last_bits INTEGER NOT NULL DEFAULT 6,
            updated_at TEXT DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(n_mod_210, e_val, c_jacobi, p_mod_210, q_mod_210)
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
            e TEXT,
            n TEXT,
            c TEXT,
            ml_hint_summary TEXT,
            method_used TEXT,
            probes_used INTEGER,
            recovered_m TEXT,
            recovered_d TEXT,
            vault_hash TEXT,
            unsealed_p TEXT,
            unsealed_q TEXT,
            unsealed_d TEXT,
            unsealed_m TEXT,
            verified_match INTEGER
        );

        CREATE TABLE IF NOT EXISTS user_decrypt_runs (
            test_id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT DEFAULT CURRENT_TIMESTAMP,
            mode TEXT,
            bits_limit INTEGER DEFAULT 6,
            digits_limit INTEGER DEFAULT 2,
            input_desc TEXT,
            e TEXT,
            n TEXT,
            c TEXT,
            ml_hint_summary TEXT,
            method_used TEXT,
            probes_used INTEGER,
            recovered_m TEXT,
            decoded_text TEXT,
            recovered_d TEXT,
            vault_hash TEXT,
            unsealed_d TEXT,
            unsealed_m TEXT,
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
            thinking_level TEXT DEFAULT 'medium',
            input_tokens INTEGER DEFAULT 0,
            thought_tokens INTEGER DEFAULT 0,
            cached_tokens INTEGER DEFAULT 0,
            output_tokens INTEGER DEFAULT 0,
            total_tokens INTEGER DEFAULT 0,
            cost_usd REAL DEFAULT 0.0,
            cost_gbp REAL DEFAULT 0.0,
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
            e TEXT,
            n TEXT,
            c TEXT,
            true_p TEXT,
            true_q TEXT,
            true_ratio REAL,
            pred_ratio_q50 REAL,
            probes_used INTEGER,
            reason TEXT
        );
        """)

        _ensure_columns(conn, "lab_state", {
            "current_bits": "INTEGER NOT NULL DEFAULT 6",
            "current_digits": "INTEGER NOT NULL DEFAULT 2",
            "best_accuracy": "REAL NOT NULL DEFAULT 0.0",
            "best_avg_probes": "REAL NOT NULL DEFAULT 128.0",
            "best_keys_per_sec": "REAL NOT NULL DEFAULT 0.0",
            "total_cycles": "INTEGER NOT NULL DEFAULT 0",
            "api_calls_made": "INTEGER NOT NULL DEFAULT 0",
            "api_calls_saved": "INTEGER NOT NULL DEFAULT 0",
            "total_spend_usd": "REAL NOT NULL DEFAULT 0.0",
            "total_spend_gbp": "REAL NOT NULL DEFAULT 0.0",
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
        _ensure_columns(conn, "api_ledger", {
            "bits": "INTEGER DEFAULT 6",
            "thinking_level": "TEXT DEFAULT 'medium'",
            "cost_usd": "REAL DEFAULT 0.0",
            "cost_gbp": "REAL DEFAULT 0.0",
        })
        _ensure_columns(conn, "failure_forensics", {"bits": "INTEGER DEFAULT 6"})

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
    """Upserts observed (n mod 30, e, Jacobi remainder) -> (p mod 30, q mod 30) rules."""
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


def record_mod210_batch(rows: list[dict]) -> None:
    """Upserts Times-Table Mod-210 prime-pair patterns for high-precision elimination."""
    if not rows:
        return
    with get_conn() as conn:
        conn.executemany(
            """
            INSERT INTO prime_atlas_mod210
                (n_mod_210, e_val, c_jacobi, p_mod_210, q_mod_210, crossed_off_pct, hits, last_bits)
            VALUES (?, ?, ?, ?, ?, ?, 1, ?)
            ON CONFLICT(n_mod_210, e_val, c_jacobi, p_mod_210, q_mod_210) DO UPDATE SET
                hits = hits + 1,
                crossed_off_pct = (crossed_off_pct + excluded.crossed_off_pct) * 0.5,
                last_bits = MAX(last_bits, excluded.last_bits),
                updated_at = CURRENT_TIMESTAMP
            """,
            [
                (
                    r["n_mod_210"], r["e_val"], r["c_jacobi"],
                    r["p_mod_210"], r["q_mod_210"],
                    r["crossed_off_pct"], r["last_bits"],
                )
                for r in rows
            ],
        )


def get_mod210_priors(n_mod_210: int, e_val: int, c_jacobi: int) -> list[dict]:
    """Queries the accumulated Mod-210 Times-Table database for ranked prime-pair residues."""
    with get_conn() as conn:
        rows = conn.execute(
            """
            SELECT p_mod_210, q_mod_210, hits, crossed_off_pct
            FROM prime_atlas_mod210
            WHERE n_mod_210 = ? AND e_val = ? AND c_jacobi = ?
            ORDER BY hits DESC
            LIMIT 16
            """,
            (n_mod_210, e_val, c_jacobi),
        ).fetchall()
        if not rows:
            rows = conn.execute(
                """
                SELECT p_mod_210, q_mod_210, SUM(hits) AS hits, AVG(crossed_off_pct) AS crossed_off_pct
                FROM prime_atlas_mod210
                WHERE n_mod_210 = ?
                GROUP BY p_mod_210, q_mod_210
                ORDER BY hits DESC
                LIMIT 16
                """,
                (n_mod_210,),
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
