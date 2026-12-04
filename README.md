# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`193-bit` RSA** (`n <= 12,554,203,470,773,361,527,671,578,846,415,332,832,204,710,888,928,069,025,791`, ~`59` digits)
- **Max Secret Text:** **`24 UTF-8 char(s) (or 35 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 6,277,101,735,386,680,763,835,789,423,207,666,416,102,355,444,464,034,512,895`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
