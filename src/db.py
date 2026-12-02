import csv
import math
import sqlite3
from pathlib import Path

DB_PATH = Path("data/rsa_lab.db")
SQLITE_MAX_INT64 = (1 << 63) - 1
SQLITE_MIN_INT64 = -(1 << 63)


def _sieve_small_primes(limit: int = 997) -> tuple[int, ...]:
    sieve = bytearray(b"\x01") * (limit + 1)
    sieve[0] = sieve[1] = 0
    for p in range(2, math.isqrt(limit) + 1):
        if sieve[p]:
            sieve[p * p : limit + 1 : p] = b"\x00" * len(range(p * p, limit + 1, p))
    return tuple(i for i in range(3, limit + 1, 2) if sieve[i])


_SMALL_TRIAL_PRIMES = _sieve_small_primes(997)


def _sanitize_sql_val(val):
    """Prevents Python sqlite3 OverflowError for arbitrary-precision ints (> 63-bit)."""
    if isinstance(val, int) and not isinstance(val, bool):
        if val > SQLITE_MAX_INT64 or val < SQLITE_MIN_INT64:
            return str(val)
    return val


def _sanitize_params(params):
    if isinstance(params, dict):
        return {k: _sanitize_sql_val(v) for k, v in params.items()}
    if isinstance(params, (tuple, list)):
        return tuple(_sanitize_sql_val(v) for v in params)
    return params


class BigIntCursor(sqlite3.Cursor):
    def execute(self, sql, parameters=None):
        if parameters is None:
            return super().execute(sql)
        return super().execute(sql, _sanitize_params(parameters))

    def executemany(self, sql, seq_of_parameters):
        return super().executemany(sql, (_sanitize_params(p) for p in seq_of_parameters))


class BigIntConnection(sqlite3.Connection):
    def cursor(self, factory=BigIntCursor):
        return super().cursor(factory)

    def execute(self, sql, parameters=None):
        cur = self.cursor()
        return cur.execute(sql, parameters)

    def executemany(self, sql, seq_of_parameters):
        cur = self.cursor()
        return cur.executemany(sql, seq_of_parameters)


def get_conn() -> BigIntConnection:
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH, factory=BigIntConnection)
    conn.row_factory = sqlite3.Row
    return conn


def _ensure_columns(conn: sqlite3.Connection, table_name: str, columns: dict[str, str]) -> None:
    existing = {row["name"] for row in conn.execute(f'PRAGMA table_info("{table_name}")').fetchall()}
    for col_name, col_def in columns.items():
        if col_name not in existing:
            conn.execute(f'ALTER TABLE "{table_name}" ADD COLUMN "{col_name}" {col_def}')


def _migrate_bigint_columns_to_text(
    conn: sqlite3.Connection,
    table_name: str,
    bigint_cols: set[str],
) -> None:
    """
    Atomically converts existing INTEGER-affinity big-number columns to TEXT affinity while
    preserving PRIMARY KEY, UNIQUE constraints, and secondary indexes. Runs once, zero data loss.
    """
    cols = conn.execute(f'PRAGMA table_info("{table_name}")').fetchall()
    if not cols:
        return
    needs_mig = any(
        (c["name"] in bigint_cols) and (str(c["type"] or "").upper() != "TEXT")
        for c in cols
    )
    if not needs_mig:
        return

    unique_col_sets: list[list[str]] = []
    regular_indexes: list[tuple[str, bool, list[str]]] = []
    for idx_row in conn.execute(f'PRAGMA index_list("{table_name}")').fetchall():
        idx_name = str(idx_row["name"])
        origin = str(idx_row["origin"] or "")
        is_unique = bool(idx_row["unique"])
        idx_cols = [
            str(ic["name"])
            for ic in sorted(
                conn.execute(f'PRAGMA index_info("{idx_name}")').fetchall(),
                key=lambda r: int(r["seqno"]),
            )
            if ic["name"] is not None
        ]
        if not idx_cols:
            continue
        if origin == "u" and is_unique:
            unique_col_sets.append(idx_cols)
        elif origin == "c":
            regular_indexes.append((idx_name, is_unique, idx_cols))

    master_row = conn.execute(
        "SELECT sql FROM sqlite_master WHERE type = 'table' AND name = ?",
        (table_name,),
    ).fetchone()
    has_autoinc = bool(master_row and "AUTOINCREMENT" in str(master_row["sql"] or "").upper())

    pk_cols = sorted([c for c in cols if int(c["pk"]) > 0], key=lambda c: int(c["pk"]))
    is_single_int_pk = (
        len(pk_cols) == 1
        and str(pk_cols[0]["type"] or "").upper() == "INTEGER"
        and pk_cols[0]["name"] not in bigint_cols
    )

    col_defs: list[str] = []
    col_names: list[str] = []
    select_exprs: list[str] = []

    for c in cols:
        cname = c["name"]
        col_names.append(f'"{cname}"')
        if cname in bigint_cols:
            ctype = "TEXT"
            select_exprs.append(
                f'CASE WHEN "{cname}" IS NULL THEN NULL '
                f"WHEN typeof(\"{cname}\") = 'integer' THEN printf('%d', \"{cname}\") "
                f'ELSE CAST("{cname}" AS TEXT) END'
            )
        else:
            ctype = c["type"] or "TEXT"
            select_exprs.append(f'"{cname}"')

        parts = [f'"{cname}"', ctype]
        if is_single_int_pk and cname == pk_cols[0]["name"]:
            parts.append("PRIMARY KEY AUTOINCREMENT" if has_autoinc else "PRIMARY KEY")
        else:
            if c["notnull"]:
                parts.append("NOT NULL")
            if c["dflt_value"] is not None:
                parts.append(f"DEFAULT {c['dflt_value']}")
        col_defs.append(" ".join(parts))

    if len(pk_cols) > 1 or (len(pk_cols) == 1 and not is_single_int_pk):
        pk_expr = ", ".join(f'"{c["name"]}"' for c in pk_cols)
        col_defs.append(f"PRIMARY KEY ({pk_expr})")

    for u_cols in unique_col_sets:
        u_expr = ", ".join(f'"{col}"' for col in u_cols)
        col_defs.append(f"UNIQUE ({u_expr})")

    tmp_table = f"{table_name}__v72_bigint_mig"
    conn.execute(f'DROP TABLE IF EXISTS "{tmp_table}"')
    conn.execute(f'CREATE TABLE "{tmp_table}" ({", ".join(col_defs)})')
    conn.execute(
        f'INSERT INTO "{tmp_table}" ({", ".join(col_names)}) '
        f'SELECT {", ".join(select_exprs)} FROM "{table_name}"'
    )
    conn.execute(f'DROP TABLE "{table_name}"')
    conn.execute(f'ALTER TABLE "{tmp_table}" RENAME TO "{table_name}"')

    for idx_name, is_unique, idx_cols in regular_indexes:
        uniq_kw = "UNIQUE " if is_unique else ""
        c_expr = ", ".join(f'"{col}"' for col in idx_cols)
        conn.execute(f'CREATE {uniq_kw}INDEX IF NOT EXISTS "{idx_name}" ON "{table_name}" ({c_expr})')

    print(f"[DB MIGRATION] Upgraded `{table_name}` big-integer columns to exact 2048-bit TEXT.", flush=True)


def init_db() -> None:
    with get_conn() as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS lab_state (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                current_bits INTEGER NOT NULL DEFAULT 6,
                current_digits INTEGER NOT NULL DEFAULT 2,
                best_accuracy REAL NOT NULL DEFAULT 0.0,
                best_avg_probes REAL NOT NULL DEFAULT 0.0,
                best_keys_per_sec REAL NOT NULL DEFAULT 0.0,
                total_cycles INTEGER NOT NULL DEFAULT 0,
                api_calls_made INTEGER NOT NULL DEFAULT 0,
                api_calls_saved INTEGER NOT NULL DEFAULT 0,
                total_spend_usd REAL NOT NULL DEFAULT 0.0,
                total_spend_gbp REAL NOT NULL DEFAULT 0.0
            )
            """
        )
        conn.execute("INSERT OR IGNORE INTO lab_state (id) VALUES (1)")
        _ensure_columns(
            conn,
            "lab_state",
            {
                "current_bits": "INTEGER NOT NULL DEFAULT 6",
                "current_digits": "INTEGER NOT NULL DEFAULT 2",
                "best_accuracy": "REAL NOT NULL DEFAULT 0.0",
                "best_avg_probes": "REAL NOT NULL DEFAULT 0.0",
                "best_keys_per_sec": "REAL NOT NULL DEFAULT 0.0",
                "total_cycles": "INTEGER NOT NULL DEFAULT 0",
                "api_calls_made": "INTEGER NOT NULL DEFAULT 0",
                "api_calls_saved": "INTEGER NOT NULL DEFAULT 0",
                "total_spend_usd": "REAL NOT NULL DEFAULT 0.0",
                "total_spend_gbp": "REAL NOT NULL DEFAULT 0.0",
            },
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS cycle_runs (
                cycle_id INTEGER PRIMARY KEY AUTOINCREMENT,
                bits INTEGER,
                digits INTEGER,
                unique_test_n INTEGER,
                ml_r2 REAL,
                blind_acc REAL,
                ml_acc REAL,
                ml_lift_acc REAL,
                blind_probes REAL,
                ml_probes REAL,
                keys_per_sec REAL,
                eliminated_pct REAL,
                bit_accuracy_map TEXT,
                method_breakdown TEXT,
                used_gemini INTEGER,
                code_promoted INTEGER,
                escalated INTEGER,
                summary TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS blind_audit_logs (
                audit_id INTEGER PRIMARY KEY AUTOINCREMENT,
                cycle_id INTEGER,
                phase TEXT,
                bits INTEGER,
                digits INTEGER,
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
                verified_match INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS failure_forensics (
                fail_id INTEGER PRIMARY KEY AUTOINCREMENT,
                cycle_id INTEGER,
                bits INTEGER,
                digits INTEGER,
                e TEXT,
                n TEXT,
                c TEXT,
                true_p TEXT,
                true_q TEXT,
                true_ratio REAL,
                pred_ratio_q50 REAL,
                probes_used INTEGER,
                reason TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS user_decrypt_runs (
                test_id INTEGER PRIMARY KEY AUTOINCREMENT,
                mode TEXT,
                bits_limit INTEGER,
                digits_limit INTEGER,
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
                verified INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS prime_elimination_table (
                n_mod_30 INTEGER NOT NULL,
                e_val INTEGER NOT NULL,
                c_jacobi INTEGER NOT NULL,
                p_mod_30 INTEGER NOT NULL,
                q_mod_30 INTEGER NOT NULL,
                sample_n TEXT,
                sample_c TEXT,
                sample_p TEXT,
                sample_q TEXT,
                crossed_off_pct REAL,
                hits INTEGER NOT NULL DEFAULT 1,
                last_bits INTEGER,
                PRIMARY KEY (n_mod_30, e_val, c_jacobi, p_mod_30, q_mod_30)
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS prime_atlas_mod210 (
                n_mod_210 INTEGER NOT NULL,
                e_val INTEGER NOT NULL,
                c_jacobi INTEGER NOT NULL,
                p_mod_210 INTEGER NOT NULL,
                q_mod_210 INTEGER NOT NULL,
                crossed_off_pct REAL,
                hits INTEGER NOT NULL DEFAULT 1,
                last_bits INTEGER,
                PRIMARY KEY (n_mod_210, e_val, c_jacobi, p_mod_210, q_mod_210)
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS evolved_equations (
                eq_id INTEGER PRIMARY KEY AUTOINCREMENT,
                bits INTEGER,
                source TEXT,
                target_name TEXT,
                expression TEXT,
                train_score REAL,
                test_score REAL,
                verified INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS hypothesis_ledger (
                hyp_id INTEGER PRIMARY KEY AUTOINCREMENT,
                bits INTEGER,
                digits INTEGER,
                source TEXT,
                title TEXT,
                formula_or_rule TEXT,
                practice_gain REAL,
                test_gain REAL,
                verified INTEGER,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS api_ledger (
                call_id INTEGER PRIMARY KEY AUTOINCREMENT,
                bits INTEGER,
                digits INTEGER,
                model TEXT,
                thinking_level TEXT DEFAULT 'high',
                input_tokens INTEGER,
                thought_tokens INTEGER,
                cached_tokens INTEGER,
                output_tokens INTEGER,
                total_tokens INTEGER,
                cost_usd REAL DEFAULT 0.0,
                cost_gbp REAL DEFAULT 0.0,
                promoted INTEGER,
                rationale TEXT,
                diff_text TEXT,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )

        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS number_discovery_atlas (
                obs_id INTEGER PRIMARY KEY AUTOINCREMENT,
                cycle_id INTEGER,
                bits INTEGER,
                outcome TEXT,
                method_used TEXT,
                probes_used INTEGER,
                e TEXT,
                n TEXT,
                c TEXT,
                p TEXT,
                q TEXT,
                q_over_p REAL,
                n_mod_210 INTEGER,
                p_mod_210 INTEGER,
                q_mod_210 INTEGER,
                n_digital_root INTEGER,
                p_digital_root INTEGER,
                q_digital_root INTEGER,
                n_last_digit INTEGER,
                p_last_digit INTEGER,
                q_last_digit INTEGER,
                sq_shadow TEXT,
                sq_shadow_bits INTEGER,
                fermat_gap_bits REAL,
                pm1_cofactor_bits INTEGER,
                pp1_cofactor_bits INTEGER,
                shadow_collapse_pct REAL,
                n_bit_density REAL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_discovery_bits_outcome ON number_discovery_atlas (bits, outcome)"
        )

        _migrate_bigint_columns_to_text(
            conn,
            "blind_audit_logs",
            {"e", "n", "c", "recovered_m", "recovered_d", "unsealed_p", "unsealed_q", "unsealed_d", "unsealed_m"},
        )
        _migrate_bigint_columns_to_text(
            conn,
            "failure_forensics",
            {"e", "n", "c", "true_p", "true_q"},
        )
        _migrate_bigint_columns_to_text(
            conn,
            "user_decrypt_runs",
            {"e", "n", "c", "recovered_m", "recovered_d", "unsealed_d", "unsealed_m"},
        )
        _migrate_bigint_columns_to_text(
            conn,
            "prime_elimination_table",
            {"sample_n", "sample_c", "sample_p", "sample_q"},
        )

        conn.execute(
            """
            CREATE UNIQUE INDEX IF NOT EXISTS idx_prime_elim_conflict
            ON prime_elimination_table (n_mod_30, e_val, c_jacobi, p_mod_30, q_mod_30)
            """
        )
        conn.execute(
            """
            CREATE UNIQUE INDEX IF NOT EXISTS idx_prime_atlas210_conflict
            ON prime_atlas_mod210 (n_mod_210, e_val, c_jacobi, p_mod_210, q_mod_210)
            """
        )


def get_state() -> dict:
    with get_conn() as conn:
        row = conn.execute("SELECT * FROM lab_state WHERE id = 1").fetchone()
    return dict(row) if row else {}


def update_state(**kwargs) -> None:
    if not kwargs:
        return
    cols = ", ".join(f'"{k}" = ?' for k in kwargs)
    vals = list(kwargs.values())
    with get_conn() as conn:
        conn.execute(f"UPDATE lab_state SET {cols} WHERE id = 1", vals)


def record_prime_elimination_batch(rows: list[dict]) -> None:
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
                crossed_off_pct = excluded.crossed_off_pct,
                last_bits = MAX(last_bits, excluded.last_bits)
            """,
            [
                (
                    int(r["n_mod_30"]),
                    int(r["e_val"]),
                    int(r["c_jacobi"]),
                    int(r["p_mod_30"]),
                    int(r["q_mod_30"]),
                    str(r["sample_n"]),
                    str(r["sample_c"]),
                    str(r["sample_p"]),
                    str(r["sample_q"]),
                    float(r["crossed_off_pct"]),
                    int(r["last_bits"]),
                )
                for r in rows
            ],
        )


def get_prime_elimination_priors(n_mod_30: int, e_val: int, c_jacobi: int) -> list[sqlite3.Row]:
    with get_conn() as conn:
        return conn.execute(
            """
            SELECT p_mod_30, q_mod_30, hits
            FROM prime_elimination_table
            WHERE n_mod_30 = ? AND e_val = ? AND c_jacobi = ?
            ORDER BY hits DESC
            """,
            (int(n_mod_30), int(e_val), int(c_jacobi)),
        ).fetchall()


def record_mod210_batch(rows: list[dict]) -> None:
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
                crossed_off_pct = excluded.crossed_off_pct,
                last_bits = MAX(last_bits, excluded.last_bits)
            """,
            [
                (
                    int(r["n_mod_210"]),
                    int(r["e_val"]),
                    int(r["c_jacobi"]),
                    int(r["p_mod_210"]),
                    int(r["q_mod_210"]),
                    float(r["crossed_off_pct"]),
                    int(r["last_bits"]),
                )
                for r in rows
            ],
        )


def get_mod210_priors(n_mod_210: int, e_val: int, c_jacobi: int) -> list[sqlite3.Row]:
    with get_conn() as conn:
        return conn.execute(
            """
            SELECT p_mod_210, q_mod_210, hits
            FROM prime_atlas_mod210
            WHERE n_mod_210 = ? AND e_val = ? AND c_jacobi = ?
            ORDER BY hits DESC
            """,
            (int(n_mod_210), int(e_val), int(c_jacobi)),
        ).fetchall()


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
            (
                int(bits),
                str(source),
                str(target_name),
                str(expression),
                float(train_score),
                float(test_score),
                int(verified),
            ),
        )


def get_top_evolved_equations(limit: int = 10) -> list[sqlite3.Row]:
    with get_conn() as conn:
        return conn.execute(
            """
            SELECT * FROM evolved_equations
            ORDER BY verified DESC, test_score DESC, rowid DESC
            LIMIT ?
            """,
            (int(limit),),
        ).fetchall()


def _safe_ratio_float(num: int, den: int) -> float:
    if num <= 0 or den <= 0:
        return 1.0
    shift = max(0, max(num.bit_length(), den.bit_length()) - 500)
    return float(num >> shift) / max(1.0, float(den >> shift))


def _digital_root(val: int) -> int:
    if val <= 0:
        return 0
    r = val % 9
    return 9 if r == 0 else r


def _cofactor_bits_after_small_primes(val: int) -> int:
    """Strips prime factors <= 997 from `val` and returns bit-length of remaining cofactor."""
    rem = abs(int(val))
    if rem <= 1:
        return 0
    tz = (rem & -rem).bit_length() - 1
    if tz:
        rem >>= tz
    for sp in _SMALL_TRIAL_PRIMES:
        if sp * sp > rem:
            break
        if rem % sp == 0:
            while rem % sp == 0:
                rem //= sp
    if 1 < rem <= 997:
        return 0
    return 0 if rem <= 1 else rem.bit_length()


def build_discovery_observation(
    cycle_id: int,
    bits: int,
    outcome: str,
    method_used: str,
    probes_used: int,
    e: int,
    n: int,
    c: int,
    p: int,
    q: int,
) -> dict:
    """Computes exact arbitrary-precision shadow-compression & pattern metrics for one key."""
    p, q = min(int(p), int(q)), max(int(p), int(q))
    n, e, c = int(n), int(e), int(c)
    r = math.isqrt(n)
    ceil_r = r if r * r == n else r + 1
    sq_shadow = ceil_r * ceil_r - n
    a_mid = (p + q) // 2
    fermat_gap = max(1, a_mid - r)

    pm1_cof = _cofactor_bits_after_small_primes(p - 1)
    pp1_cof = _cofactor_bits_after_small_primes(p + 1)
    p_bits = max(1, p.bit_length())
    best_collapse = max(0.0, (1.0 - min(pm1_cof, pp1_cof) / float(p_bits)) * 100.0)

    return {
        "cycle_id": int(cycle_id),
        "bits": int(bits),
        "outcome": str(outcome),
        "method_used": str(method_used),
        "probes_used": int(probes_used),
        "e": str(e),
        "n": str(n),
        "c": str(c),
        "p": str(p),
        "q": str(q),
        "q_over_p": round(_safe_ratio_float(q, p), 4),
        "n_mod_210": int(n % 210),
        "p_mod_210": int(p % 210),
        "q_mod_210": int(q % 210),
        "n_digital_root": _digital_root(n),
        "p_digital_root": _digital_root(p),
        "q_digital_root": _digital_root(q),
        "n_last_digit": int(n % 10),
        "p_last_digit": int(p % 10),
        "q_last_digit": int(q % 10),
        "sq_shadow": str(sq_shadow),
        "sq_shadow_bits": int(sq_shadow.bit_length()),
        "fermat_gap_bits": round(math.log2(fermat_gap), 2),
        "pm1_cofactor_bits": int(pm1_cof),
        "pp1_cofactor_bits": int(pp1_cof),
        "shadow_collapse_pct": round(best_collapse, 1),
        "n_bit_density": round(n.bit_count() / float(max(1, n.bit_length())), 4),
    }


def record_number_discovery_batch(rows: list[dict]) -> None:
    if not rows:
        return
    with get_conn() as conn:
        conn.executemany(
            """
            INSERT INTO number_discovery_atlas (
                cycle_id, bits, outcome, method_used, probes_used,
                e, n, c, p, q, q_over_p,
                n_mod_210, p_mod_210, q_mod_210,
                n_digital_root, p_digital_root, q_digital_root,
                n_last_digit, p_last_digit, q_last_digit,
                sq_shadow, sq_shadow_bits, fermat_gap_bits,
                pm1_cofactor_bits, pp1_cofactor_bits, shadow_collapse_pct, n_bit_density
            )
            VALUES (
                :cycle_id, :bits, :outcome, :method_used, :probes_used,
                :e, :n, :c, :p, :q, :q_over_p,
                :n_mod_210, :p_mod_210, :q_mod_210,
                :n_digital_root, :p_digital_root, :q_digital_root,
                :n_last_digit, :p_last_digit, :q_last_digit,
                :sq_shadow, :sq_shadow_bits, :fermat_gap_bits,
                :pm1_cofactor_bits, :pp1_cofactor_bits, :shadow_collapse_pct, :n_bit_density
            )
            """,
            rows,
        )


def get_discovery_insights_for_gemini(bits: int) -> dict:
    """Builds a compact shadow-compression & failure-pattern summary for Gemini 4 Hydrogen."""
    with get_conn() as conn:
        totals = conn.execute(
            """
            SELECT outcome, COUNT(*) AS cnt,
                   ROUND(AVG(probes_used), 1) AS avg_p,
                   ROUND(AVG(shadow_collapse_pct), 1) AS avg_col,
                   ROUND(AVG(fermat_gap_bits), 2) AS avg_fgap,
                   ROUND(AVG(pm1_cofactor_bits), 1) AS avg_pm1,
                   ROUND(AVG(pp1_cofactor_bits), 1) AS avg_pp1
            FROM number_discovery_atlas
            WHERE bits >= ?
            GROUP BY outcome
            """,
            (max(6, int(bits) - 3),),
        ).fetchall()
        hard_rows = conn.execute(
            """
            SELECT bits, n, p, q, q_over_p, sq_shadow_bits, fermat_gap_bits,
                   pm1_cofactor_bits, pp1_cofactor_bits, shadow_collapse_pct, n_mod_210
            FROM number_discovery_atlas
            WHERE outcome = 'FAILED'
            ORDER BY bits DESC, obs_id DESC
            LIMIT 6
            """
        ).fetchall()

    return {
        "window_min_bits": max(6, int(bits) - 3),
        "outcome_shadow_profile": [dict(r) for r in totals],
        "recent_unsolved_exact_keys": [dict(r) for r in hard_rows],
    }


def export_discovery_dossier(
    report_path: str | Path = "reports/DISCOVERY_DOSSIER.md",
    csv_path: str | Path = "reports/number_discovery_atlas.csv",
) -> str:
    """
    Exports a rich Markdown Number Discovery Dossier + recent CSV sample so the user & AI
    can inspect exact big numbers, shadow-compression shortcuts, and statistical anomalies.
    """
    rep_p = Path(report_path)
    csv_p = Path(csv_path)
    rep_p.parent.mkdir(parents=True, exist_ok=True)

    with get_conn() as conn:
        summary = conn.execute(
            """
            SELECT COUNT(*) AS total,
                   COALESCE(SUM(CASE WHEN outcome='SOLVED' THEN 1 ELSE 0 END), 0) AS solved,
                   COALESCE(SUM(CASE WHEN outcome='FAILED' THEN 1 ELSE 0 END), 0) AS failed,
                   COALESCE(MIN(bits), 0) AS min_b,
                   COALESCE(MAX(bits), 0) AS max_b
            FROM number_discovery_atlas
            """
        ).fetchone()

        by_outcome = conn.execute(
            """
            SELECT outcome, COUNT(*) AS cnt,
                   ROUND(AVG(probes_used), 1) AS avg_probes,
                   ROUND(AVG(q_over_p), 2) AS avg_ratio,
                   ROUND(AVG(shadow_collapse_pct), 1) AS avg_collapse,
                   ROUND(AVG(pm1_cofactor_bits), 1) AS avg_pm1,
                   ROUND(AVG(pp1_cofactor_bits), 1) AS avg_pp1,
                   ROUND(AVG(fermat_gap_bits), 2) AS avg_fgap,
                   ROUND(AVG(n_bit_density), 4) AS avg_dens
            FROM number_discovery_atlas
            GROUP BY outcome
            """
        ).fetchall()

        by_method = conn.execute(
            """
            SELECT method_used, COUNT(*) AS cnt,
                   ROUND(AVG(bits), 1) AS avg_bits,
                   ROUND(AVG(probes_used), 1) AS avg_probes,
                   ROUND(AVG(shadow_collapse_pct), 1) AS avg_collapse,
                   ROUND(AVG(fermat_gap_bits), 2) AS avg_fgap
            FROM number_discovery_atlas
            WHERE outcome = 'SOLVED'
            GROUP BY method_used
            ORDER BY cnt DESC
            LIMIT 12
            """
        ).fetchall()

        top_shortcuts = conn.execute(
            """
            SELECT bits, method_used, probes_used, n, p, q, sq_shadow,
                   pm1_cofactor_bits, pp1_cofactor_bits, shadow_collapse_pct
            FROM number_discovery_atlas
            WHERE outcome = 'SOLVED'
            ORDER BY bits DESC, shadow_collapse_pct DESC, probes_used ASC
            LIMIT 12
            """
        ).fetchall()

        hard_unsolved = conn.execute(
            """
            SELECT bits, n, e, p, q, q_over_p, n_mod_210, n_digital_root,
                   sq_shadow, fermat_gap_bits, pm1_cofactor_bits, pp1_cofactor_bits, shadow_collapse_pct
            FROM number_discovery_atlas
            WHERE outcome = 'FAILED'
            ORDER BY bits DESC, obs_id DESC
            LIMIT 15
            """
        ).fetchall()

        recent_csv_rows = conn.execute(
            """
            SELECT obs_id, cycle_id, bits, outcome, method_used, probes_used,
                   e, n, p, q, q_over_p, n_mod_210, p_mod_210, q_mod_210,
                   n_digital_root, p_digital_root, q_digital_root,
                   n_last_digit, p_last_digit, q_last_digit,
                   sq_shadow, sq_shadow_bits, fermat_gap_bits,
                   pm1_cofactor_bits, pp1_cofactor_bits, shadow_collapse_pct, n_bit_density
            FROM number_discovery_atlas
            ORDER BY obs_id DESC
            LIMIT 1000
            """
        ).fetchall()

    if recent_csv_rows:
        fieldnames = list(recent_csv_rows[0].keys())
        with csv_p.open("w", newline="", encoding="utf-8") as fh:
            writer = csv.DictWriter(fh, fieldnames=fieldnames)
            writer.writeheader()
            for r in recent_csv_rows:
                writer.writerow(dict(r))

    lines = [
        "# Prime Ladder v7.2 — Number Discovery & Shadow-Compression Dossier",
        f"- **Exact Numbers Cataloged (2048-bit Lossless TEXT):** `{summary['total']}` total (`{summary['solved']}` SOLVED | `{summary['failed']}` FAILED) across `{summary['min_b']}b`–`{summary['max_b']}b`",
        f"- **Machine-Readable Dataset:** `reports/number_discovery_atlas.csv` (latest `{len(recent_csv_rows)}` exact records for ML & chat analysis)",
        "",
        "## 1. Solved vs. Unsolved Shadow-Compression Fingerprint (Where Shortcuts Hide)",
        "| Outcome | Keys | Avg Probes | Avg `q/p` | Avg `(p±1)` Collapse % | Avg `(p-1)` Leftover Bits | Avg `(p+1)` Leftover Bits | Avg Fermat Gap Bits | Avg Bit Density |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for r in by_outcome:
        lines.append(
            f"| **{r['outcome']}** | {r['cnt']} | {r['avg_probes']} | {r['avg_ratio']} | "
            f"**{r['avg_collapse']}%** | {r['avg_pm1']}b | {r['avg_pp1']}b | {r['avg_fgap']}b | {r['avg_dens']} |"
        )

    lines += [
        "",
        "## 2. Which Compression / Twisted-Clock Engine Cracks Which Shadow?",
        "| Winning Engine | Cracked Keys | Avg Bits | Avg Probes | Avg `(p±1)` Collapse % | Avg Fermat Gap Bits |",
        "|---|---:|---:|---:|---:|---:|",
    ]
    for r in by_method:
        lines.append(
            f"| `{r['method_used']}` | {r['cnt']} | {r['avg_bits']}b | {r['avg_probes']}p | "
            f"{r['avg_collapse']}% | {r['avg_fgap']}b |"
        )

    lines += [
        "",
        "## 3. Top 12 Biggest High-Bit Compression Shortcuts Observed (Exact Digits)",
        "| Bits | Engine (Probes) | Exact `n` | Exact `p * q` | Nearest-Square Shadow `ceil(sqrt(n))^2 - n` | `(p-1)/(p+1)` Leftover Bits | Collapse % |",
        "|---:|---|---|---|---|---|---:|",
    ]
    for r in top_shortcuts:
        lines.append(
            f"| **{r['bits']}b** | `{r['method_used']}` ({r['probes_used']}p) | `{r['n']}` | `{r['p']} * {r['q']}` | "
            f"`{r['sq_shadow']}` | `{r['pm1_cofactor_bits']}b / {r['pp1_cofactor_bits']}b` | **{r['shadow_collapse_pct']}%** |"
        )

    lines += [
        "",
        "## 4. Top 15 Unsolved Frontier Keys (Drop Into Chat for Joint Theory Building!)",
        "| Bits | Exact `n` | Exact `p * q` | `q/p` | `n%210` / DigRoot | Nearest-Sq Shadow | Fermat Gap | `(p-1)/(p+1)` Leftover | Collapse % |",
        "|---:|---|---|---:|---|---|---:|---|---:|",
    ]
    for r in hard_unsolved:
        lines.append(
            f"| **{r['bits']}b** | `{r['n']}` | `{r['p']} * {r['q']}` | `{r['q_over_p']}` | "
            f"`{r['n_mod_210']}` / `{r['n_digital_root']}` | `{r['sq_shadow']}` | `{r['fermat_gap_bits']}b` | "
            f"`{r['pm1_cofactor_bits']}b / {r['pp1_cofactor_bits']}b` | {r['shadow_collapse_pct']}% |"
        )

    dossier_md = "\n".join(lines) + "\n"
    rep_p.write_text(dossier_md, encoding="utf-8")
    return dossier_md
