# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`209-bit` RSA** (`n <= 822,752,278,660,603,021,077,484,591,278,675,252,491,367,932,816,789,931,674,304,511`, ~`63` digits)
- **Max Secret Text:** **`26 UTF-8 char(s) (or 38 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 411,376,139,330,301,510,538,742,295,639,337,626,245,683,966,408,394,965,837,152,255`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
