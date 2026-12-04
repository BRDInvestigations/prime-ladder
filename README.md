# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`201-bit` RSA** (`n <= 3,213,876,088,517,980,551,083,924,184,682,325,205,044,405,987,565,585,670,602,751`, ~`61` digits)
- **Max Secret Text:** **`25 UTF-8 char(s) (or 37 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 1,606,938,044,258,990,275,541,962,092,341,162,602,522,202,993,782,792,835,301,375`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
