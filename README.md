# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`217-bit` RSA** (`n <= 210,624,583,337,114,373,395,836,055,367,340,864,637,790,190,801,098,222,508,621,955,071`, ~`66` digits)
- **Max Secret Text:** **`27 UTF-8 char(s) (or 40 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 105,312,291,668,557,186,697,918,027,683,670,432,318,895,095,400,549,111,254,310,977,535`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
