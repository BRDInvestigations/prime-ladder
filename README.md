# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`203-bit` RSA** (`n <= 12,855,504,354,071,922,204,335,696,738,729,300,820,177,623,950,262,342,682,411,007`, ~`62` digits)
- **Max Secret Text:** **`25 UTF-8 char(s) (or 37 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 6,427,752,177,035,961,102,167,848,369,364,650,410,088,811,975,131,171,341,205,503`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
