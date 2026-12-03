# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`117-bit` RSA** (`n <= 166,153,499,473,114,484,112,975,882,535,043,071`, ~`36` digits)
- **Max Secret Text:** **`14 UTF-8 char(s) (or 21 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 83,076,749,736,557,242,056,487,941,267,521,535`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
