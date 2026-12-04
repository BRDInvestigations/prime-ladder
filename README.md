# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`179-bit` RSA** (`n <= 766,247,770,432,944,429,179,173,513,575,154,591,809,369,561,091,801,087`, ~`54` digits)
- **Max Secret Text:** **`22 UTF-8 char(s) (or 33 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 383,123,885,216,472,214,589,586,756,787,577,295,904,684,780,545,900,543`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
