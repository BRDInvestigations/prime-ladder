# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`222-bit` RSA** (`n <= 6,739,986,666,787,659,948,666,753,771,754,907,668,409,286,105,635,143,120,275,902,562,303`, ~`67` digits)
- **Max Secret Text:** **`27 UTF-8 char(s) (or 40 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 3,369,993,333,393,829,974,333,376,885,877,453,834,204,643,052,817,571,560,137,951,281,151`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
