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
    Computes exact modulus, integer, UTF-8 byte, and Base-42 text limits for a B-bit RSA stage.
    Using max_safe_m = 2^(bits-1) - 1 guarantees m < n for EVERY valid B-bit modulus n.
    """
    bits = max(6, int(bits))
    min_n = 1 << (bits - 1)
    max_n = (1 << bits) - 1
    max_safe_m = min_n - 1
    approx_digits = len(str(max_n))

    max_utf8_bytes = max(0, (bits - 1) // 8)
    if max_safe_m < BASE - 1:
        max_b42_chars = 1
    else:
        max_b42_chars = 1
        while (BASE ** (max_b42_chars + 1)) - 1 <= max_safe_m:
            max_b42_chars += 1

    if max_utf8_bytes >= 1:
        char_note = f"{max_utf8_bytes} UTF-8 char(s) (or {max_b42_chars} B42)"
    else:
        char_note = "1 letter (B42)"

    return {
        "bits": bits,
        "min_n": min_n,
        "max_n": max_n,
        "approx_digits": approx_digits,
        "max_safe_m": max_safe_m,
        "max_utf8_bytes": max_utf8_bytes,
        "max_chars": max_utf8_bytes if max_utf8_bytes >= 1 else max_b42_chars,
        "max_b42_chars": max_b42_chars,
        "char_note": char_note,
    }


def _encode_base42(text: str) -> tuple[int, str]:
    upper = text.upper()
    invalid = [ch for ch in upper if ch not in CHAR_TO_VAL]
    if invalid:
        raise ValueError(
            f"Unsupported Base-42 character(s) {invalid}. Allowed: A-Z, 0-9, space, and .,!? (or use UTF8:)."
        )
    m_val = 0
    for ch in upper:
        m_val = m_val * BASE + CHAR_TO_VAL[ch]
    return m_val, upper


def encode_user_message(raw_input: str, bits: int) -> dict:
    """
    Converts user workflow input into integer `m` and enforces B-bit capacity:
      - Pure digits -> raw integer mode (e.g. `123456789`)
      - Plain text or `UTF8:...` / `TEXT:...` -> Standard Big-Endian UTF-8 bytes
        (the universal RSA encryption standard; supports upper/lowercase, symbols, punctuation).
      - `B42:...` -> Legacy compact Base-42 uppercase encoding (fits more chars per bit).
    """
    cap = get_bit_capacity(bits)
    cleaned = raw_input.strip()
    if not cleaned:
        raise ValueError("Empty message input.")

    upper_head = cleaned.upper()
    force_utf8 = upper_head.startswith("UTF8:")
    force_b42 = upper_head.startswith("B42:")
    force_text = upper_head.startswith("TEXT:")
    if force_utf8:
        cleaned = cleaned[5:].strip()
    elif force_b42:
        cleaned = cleaned[4:].strip()
    elif force_text:
        cleaned = cleaned[5:].strip()

    if not (force_utf8 or force_b42 or force_text) and cleaned.isdigit():
        m_val = int(cleaned)
        mode = "integer"
        display = cleaned
    elif force_b42:
        m_val, display = _encode_base42(cleaned)
        mode = "text_base42"
    else:
        raw_bytes = cleaned.encode("utf-8")
        m_val = int.from_bytes(raw_bytes, "big")
        mode = "text_utf8"
        display = cleaned
        # Auto-fallback to compact Base-42 only if UTF-8 exceeds tiny bit stage and B42 fits
        if m_val > cap["max_safe_m"] and not force_utf8:
            try:
                b42_val, b42_disp = _encode_base42(cleaned)
                if 2 <= b42_val <= cap["max_safe_m"]:
                    m_val, display, mode = b42_val, b42_disp, "text_base42"
            except ValueError:
                pass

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


def _is_clean_printable_text(text: str) -> bool:
    """Checks whether decoded UTF-8 text is genuinely human-readable printable text."""
    if not text:
        return False
    for ch in text:
        code = ord(ch)
        if code < 32 or code == 127:
            return False
    alnum = sum(1 for ch in text if ch.isalnum())
    if alnum == 0:
        return False
    ascii_ok = sum(1 for ch in text if 32 <= ord(ch) <= 126)
    return (ascii_ok == len(text)) or (alnum / len(text) >= 0.5)


def try_decode_utf8(m_val: int, byteorder: str = "big") -> str | None:
    """Decodes an RSA plaintext integer as standard UTF-8 bytes if it forms clean readable text."""
    if m_val is None or m_val < 32:
        return None
    try:
        n_bytes = (int(m_val).bit_length() + 7) // 8
        raw = int(m_val).to_bytes(n_bytes, byteorder)
        if any(b < 32 or b == 127 for b in raw):
            return None
        text = raw.decode("utf-8")
        return text if _is_clean_printable_text(text) else None
    except Exception:
        return None


def _decode_raw_base42(m_val: int) -> str | None:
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


def decode_plaintext_auto(m_val: int) -> dict:
    """
    Automatically detects the most likely human encoding for a decrypted RSA integer `m`:
      1. Standard Big-Endian UTF-8 bytes (most common RSA encryption standard)
      2. Little-Endian UTF-8 bytes (alternate byte-order tools)
      3. Legacy Base-42 (compact uppercase lab codec)
    """
    u_big = try_decode_utf8(m_val, "big")
    u_lit = try_decode_utf8(m_val, "little") if u_big is None else None
    b42 = _decode_raw_base42(m_val)

    if u_big is not None:
        return {"encoding": "utf-8", "text": u_big, "utf8": u_big, "base42": b42}
    if u_lit is not None:
        return {"encoding": "utf-8-le", "text": u_lit, "utf8": u_lit, "base42": b42}
    if b42 is not None:
        return {"encoding": "base42", "text": b42, "utf8": None, "base42": b42}
    return {"encoding": "integer", "text": None, "utf8": None, "base42": None}


def try_decode_base42(m_val: int) -> str | None:
    """
    Smart auto-decoder used by run_cycle.py reports:
    Prioritizes standard Big-Endian UTF-8 (e.g. 'cathedral'), then Little-Endian UTF-8,
    then legacy Base-42 (e.g. 'LEGEND', 'HELLO', 'CAT', 'OK', 'A').
    """
    info = decode_plaintext_auto(m_val)
    if info["encoding"] == "utf-8":
        return f"UTF-8: {info['text']}"
    if info["encoding"] == "utf-8-le":
        return f"UTF-8-LE: {info['text']}"
    if info["encoding"] == "base42":
        return info["text"]
    return None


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
        f"Secret message (UTF-8 default, B42: for Base-42, or integer) "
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
        f"- **Max Secret Text:** **`{cap['char_note']}`** (Standard Big-Endian UTF-8 default)\n"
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
