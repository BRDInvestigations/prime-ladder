# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`213-bit` RSA** (`n <= 13,164,036,458,569,648,337,239,753,460,458,804,039,861,886,925,068,638,906,788,872,191`, ~`65` digits)
- **Max Secret Text:** **`26 UTF-8 char(s) (or 39 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 6,582,018,229,284,824,168,619,876,730,229,402,019,930,943,462,534,319,453,394,436,095`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
