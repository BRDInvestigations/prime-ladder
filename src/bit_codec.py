import re
from pathlib import Path

ALPHABET = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,!?"
BASE = len(ALPHABET) + 1  # 42 (1-indexed so leading spaces never vanish)
CHAR_TO_VAL = {ch: idx + 1 for idx, ch in enumerate(ALPHABET)}
VAL_TO_CHAR = {idx + 1: ch for idx, ch in enumerate(ALPHABET)}

WORKFLOW_PATH = Path(".github/workflows/rsa_ml_loop.yml")
README_PATH = Path("README.md")


def get_bit_capacity(bits: int) -> dict:
    """
    Computes exact modulus, integer, and text limits for a verified B-bit RSA stage.
    Using max_safe_m = 2^(bits-1) - 1 guarantees m < n for EVERY valid B-bit modulus n.
    """
    bits = max(6, int(bits))
    min_n = 1 << (bits - 1)
    max_n = (1 << bits) - 1
    max_safe_m = min_n - 1
    approx_digits = len(str(max_n))

    if max_safe_m < BASE - 1:
        max_chars = 1
        char_note = "1 letter (A-Z)"
    else:
        max_chars = 1
        while (BASE ** (max_chars + 1)) - 1 <= max_safe_m:
            max_chars += 1
        char_note = f"{max_chars} char(s) (A-Z/0-9)"

    return {
        "bits": bits,
        "min_n": min_n,
        "max_n": max_n,
        "approx_digits": approx_digits,
        "max_safe_m": max_safe_m,
        "max_chars": max_chars,
        "char_note": char_note,
    }


def encode_user_message(raw_input: str, bits: int) -> dict:
    """
    Converts user workflow input (integer or text) into integer `m` and enforces B-bit capacity.
    Prefix `TEXT:` forces text encoding; pure digits default to integer mode.
    """
    cap = get_bit_capacity(bits)
    cleaned = raw_input.strip()
    if not cleaned:
        raise ValueError("Empty message input.")

    force_text = cleaned.upper().startswith("TEXT:")
    if force_text:
        cleaned = cleaned[5:].strip()

    if not force_text and cleaned.isdigit():
        m_val = int(cleaned)
        mode = "integer"
        display = cleaned
    else:
        upper = cleaned.upper()
        invalid = [ch for ch in upper if ch not in CHAR_TO_VAL]
        if invalid:
            raise ValueError(
                f"Unsupported character(s) {invalid}. Allowed: A-Z, 0-9, space, and .,!?"
            )
        m_val = 0
        for ch in upper:
            m_val = m_val * BASE + CHAR_TO_VAL[ch]
        mode = "text_base42"
        display = upper

    if m_val < 2:
        raise ValueError("Encoded message integer must be >= 2.")
    if m_val > cap["max_safe_m"]:
        req_bits = m_val.bit_length() + 1
        raise ValueError(
            f"Input '{display}' encodes to m={m_val}, which requires at least {req_bits}-bit RSA, "
            f"but current verified stage is {bits}-bit "
            f"(Max safe integer: <= {cap['max_safe_m']:,} | Text: {cap['char_note']})."
        )
    return {"m": m_val, "mode": mode, "original": display, "capacity": cap}


def try_decode_base42(m_val: int) -> str | None:
    """Reverses a Base-42 integer back into readable text if every digit maps cleanly."""
    if m_val is None or m_val <= 0:
        return None
    chars = []
    cur = int(m_val)
    while cur > 0:
        cur, rem = divmod(cur, BASE)
        if rem not in VAL_TO_CHAR:
            return None
        chars.append(VAL_TO_CHAR[rem])
    return "".join(reversed(chars))


def parse_public_bundle(bundle_str: str, bits: int) -> dict:
    """Parses 'e, n, c' from user input and verifies n fits within the unlocked B-bit stage."""
    cap = get_bit_capacity(bits)
    parts = [p.strip() for p in re.split(r"[,;\s]+", bundle_str.strip()) if p.strip()]
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise ValueError("Public bundle must be three positive integers: 'e, n, c' (e.g. '7, 77, 51').")

    e, n, c = int(parts[0]), int(parts[1]), int(parts[2])
    n_bits = n.bit_length()
    if n_bits > cap["bits"]:
        raise ValueError(
            f"Modulus n={n} is {n_bits}-bit, exceeding current verified solver stage of {cap['bits']}-bit "
            f"(max n <= {cap['max_n']:,})."
        )
    if n < 15 or c <= 1 or c >= n or e < 3:
        raise ValueError("Invalid RSA public values: require n >= 15, e >= 3, and 1 < c < n.")
    return {"e": e, "n": n, "c": c, "n_bits": n_bits}


def sync_workflow_and_readme_capacity(bits: int) -> None:
    """Auto-updates workflow input descriptions and README banner whenever the AI unlocks +1 bit."""
    cap = get_bit_capacity(bits)
    msg_desc = (
        f"Secret message to encrypt & blind-crack "
        f"[Unlocked: {cap['bits']}-bit RSA (~{cap['approx_digits']}d) | {cap['char_note']} OR int <= {cap['max_safe_m']}]"
    )
    pub_desc = (
        f"OR custom Public Key & Ciphertext 'e, n, c' with NO private key "
        f"[Unlocked Max n: <= {cap['bits']}-bit / <= {cap['max_n']}]"
    )

    if WORKFLOW_PATH.exists():
        yml = WORKFLOW_PATH.read_text()
        yml = re.sub(
            r'(user_message:\s*\n\s*description:\s*")[^"]*(")',
            rf'\g<1>{msg_desc}\2',
            yml,
        )
        yml = re.sub(
            r'(user_public_bundle:\s*\n\s*description:\s*")[^"]*(")',
            rf'\g<1>{pub_desc}\2',
            yml,
        )
        WORKFLOW_PATH.write_text(yml)

    banner = (
        f"<!-- CAPACITY_START -->\n"
        f"### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)\n"
        f"- **Verified AI Stage:** Up to **`{cap['bits']}-bit` RSA** (`n <= {cap['max_n']:,}`, ~`{cap['approx_digits']}` digits)\n"
        f"- **Max Secret Text:** **`{cap['char_note']}`**\n"
        f"- **Max Raw Integer Message:** **`<= {cap['max_safe_m']:,}`**\n"
        f"<!-- CAPACITY_END -->"
    )
    if README_PATH.exists():
        content = README_PATH.read_text()
        if "<!-- CAPACITY_START -->" in content:
            content = re.sub(r"<!-- CAPACITY_START -->.*?<!-- CAPACITY_END -->", banner, content, flags=re.DOTALL)
        else:
            content = banner + "\n\n" + content
        README_PATH.write_text(content)
    else:
        README_PATH.write_text(f"# Prime Ladder — Bit-by-Bit AI & Equation Discovery Lab\n\n{banner}\n")
