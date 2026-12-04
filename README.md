# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`206-bit` RSA** (`n <= 102,844,034,832,575,377,634,685,573,909,834,406,561,420,991,602,098,741,459,288,063`, ~`63` digits)
- **Max Secret Text:** **`25 UTF-8 char(s) (or 38 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 51,422,017,416,287,688,817,342,786,954,917,203,280,710,495,801,049,370,729,644,031`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
