# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`211-bit` RSA** (`n <= 3,291,009,114,642,412,084,309,938,365,114,701,009,965,471,731,267,159,726,697,218,047`, ~`64` digits)
- **Max Secret Text:** **`26 UTF-8 char(s) (or 38 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 1,645,504,557,321,206,042,154,969,182,557,350,504,982,735,865,633,579,863,348,609,023`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
