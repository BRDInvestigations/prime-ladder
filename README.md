# RSA ML Curriculum & Blind Decryptor Lab

<!-- CAPACITY_START -->
### Live Blind Decryptor Capacity (Auto-Updated Bit-by-Bit)
- **Verified AI Stage:** Up to **`220-bit` RSA** (`n <= 1,684,996,666,696,914,987,166,688,442,938,726,917,102,321,526,408,785,780,068,975,640,575`, ~`67` digits)
- **Max Secret Text:** **`27 UTF-8 char(s) (or 40 B42)`** (Standard Big-Endian UTF-8 default)
- **Max Raw Integer Message:** **`<= 842,498,333,348,457,493,583,344,221,469,363,458,551,160,763,204,392,890,034,487,820,287`**
<!-- CAPACITY_END -->

## How to Run in GitHub Actions
1. Open the **Actions** tab and select **RSA ML & Blind Decryptor Lab**.
2. Click **Run workflow** and choose a mode:
   - `learn_and_evolve`: Trains open-book ML, tests inside the sealed blind vault (128-probe cap), and climbs digit stages automatically.
   - `decrypt_only`: Costs **$0.00 API credits**—blind-cracks your custom `user_message` or external `e, n, c` bundle using only the public key.
   - `learn_plus_decrypt`: Runs autonomous learning cycles first, then blind-decrypts your test input at the newly unlocked digit capacity.
3. Copy `reports/CHAT_REPORT.md` (or the GitHub Actions run summary) to inspect the blind-vault audit, discovered math patterns, and failure forensics.
