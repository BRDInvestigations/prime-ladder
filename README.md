# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`199-bit` RSA** (`n <= 803,469,022,129,495,137,770,981,046,170,581,301,261,101,496,891,396,417,650,687`, ~`60` digits)
- **Max Secret Text:** **`24 UTF-8 char(s) (or 36 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 401,734,511,064,747,568,885,490,523,085,290,650,630,550,748,445,698,208,825,343`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
