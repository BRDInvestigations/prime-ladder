import math
import re
from pathlib import Path

ALPHABET = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,!?"
BASE = len(ALPHABET) + 1  # 42 (1-indexed so leading spaces never vanish)
CHAR_TO_VAL = {ch: idx + 1 for idx, ch in enumerate(ALPHABET)}
VAL_TO_CHAR = {idx + 1: ch for idx, ch in enumerate(ALPHABET)}

WORKFLOW_PATH = Path(".github/workflows/rsa_ml_loop.yml")
README_PATH = Path("README.md")


def get_stage_capacity(digits: int) -> dict:
    """Computes exact integer and text limits that the current verified RSA digit stage can handle."""
    max_n = (10 ** digits) - 1
    max_safe_m = max(9, int(0.80 * (10 ** digits)))
    max_chars = 1
    while (BASE ** (max_chars + 1)) - 1 <= max_safe_m:
        max_chars += 1
    return {
        "digits": digits,
        "max_n": max_n,
        "max_safe_m": max_safe_m,
        "max_chars": max_chars,
    }


def encode_user_message(raw_input: str, digits: int) -> dict:
    """
    Converts user workflow text or integer into an integer `m` and checks stage capacity.
    Prefix `TEXT:` forces text mode; pure digits default to integer mode; letters/spaces use Base-42 text.
    """
    cap = get_stage_capacity(digits)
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
        req_digits = len(str(m_val)) + 1
        raise ValueError(
            f"Input `{display}` encodes to m={m_val}, which needs ~{req_digits}-digit RSA, "
            f"but current verified solver stage is {digits} digits "
            f"(Max safe integer: <= {cap['max_safe_m']} | Max guaranteed text: {cap['max_chars']} char(s))."
        )
    return {"m": m_val, "mode": mode, "original": display, "capacity": cap}


def try_decode_base42(m_val: int) -> str | None:
    """Reverses Base-42 integer back into readable text if all digits map cleanly."""
    if m_val <= 0:
        return None
    chars = []
    cur = m_val
    while cur > 0:
        cur, rem = divmod(cur, BASE)
        if rem not in VAL_TO_CHAR:
            return None
        chars.append(VAL_TO_CHAR[rem])
    return "".join(reversed(chars))


def parse_public_bundle(bundle_str: str, digits: int) -> dict:
    """Parses 'e, n, c' from user input and enforces current max digit capability."""
    parts = [p.strip() for p in re.split(r"[,;\s]+", bundle_str.strip()) if p.strip()]
    if len(parts) != 3 or not all(p.isdigit() for p in parts):
        raise ValueError("Public bundle must be three positive integers: `e, n, c` (e.g. `3, 899, 512`).")
    e, n, c = int(parts[0]), int(parts[1]), int(parts[2])
    n_digits = len(str(n))
    if n_digits > digits:
        raise ValueError(
            f"Modulus n={n} has {n_digits} digits, exceeding current verified solver limit of {digits} digits."
        )
    if n < 15 or c <= 1 or c >= n or e < 3:
        raise ValueError("Invalid RSA public values: require n >= 15, e >= 3, and 1 < c < n.")
    return {"e": e, "n": n, "c": c, "n_digits": n_digits}


def sync_workflow_and_readme_capacity(digits: int) -> None:
    """Auto-updates the GitHub Actions input descriptions and README capacity banner whenever digits change."""
    cap = get_stage_capacity(digits)
    msg_desc = (
        f"Secret message to encrypt & blind-crack "
        f"[Current Max: {digits}-digit RSA | <= {cap['max_chars']} char(s) A-Z/0-9 OR integer <= {cap['max_safe_m']}]"
    )
    pub_desc = (
        f"OR custom Public Key & Ciphertext 'e, n, c' with NO private key "
        f"[Current Max n: <= {digits} digits / <= {cap['max_n']}]"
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
        f"### Live Blind Decryptor Capacity (Auto-Updated)\n"
        f"- **Verified RSA Stage:** Up to **`{digits}` digits** (`n <= {cap['max_n']:,}`)\n"
        f"- **Max Secret Text Length:** **`{cap['max_chars']}` character(s)** (`A-Z, 0-9, space, .,!?`)\n"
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
        README_PATH.write_text(f"# RSA ML Curriculum Lab\n\n{banner}\n")
