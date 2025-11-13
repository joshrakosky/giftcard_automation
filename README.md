# Automation Assistant (Webstores)

This folder holds a set of point-and-click helpers that fill admin webforms for us. We use the same tools for different stores (gift cards, promos, user imports, etc.). Follow the steps below even if you have never touched code.

---

## 1. What You Need
- Windows laptop with Chrome installed  
- Python 3.9 or newer (ask IT if unsure)  
- CSV files for the store you are loading (live in `backend/data/`)  
- Login for the PROforma admin portal

If Python is not installed yet, run through the **Setup Checklist** once. After that you only repeat steps 3 and 4 when you have new data.

---

## 2. Setup Checklist (one-time)
1. Download or pull the `giftcard_automation` folder to your computer.  
2. Open Windows PowerShell and go into the project folder:
   ```
   cd C:\Users\<your name>\apps\giftcard_automation
   ```
3. Install the two required Python packages:
   ```
   pip install selenium pandas
   ```
4. Confirm Chrome opens normally.

That’s it for setup. You only need to come back here if you move to a new machine.

---

## 3. Prepare Your CSV
Every script reads a CSV from `backend/data/`. Edit the file with Excel or Google Sheets, then save as CSV (UTF-8).

| File | Used for | Key Columns |
|------|----------|-------------|
| `giftcard_import.csv` | Gift card uploads | `code`, `name`, `label`, `available_on`, `available_until`, `balance` |
| `promo_import.csv` | Promo code uploads | `promo_code`, `label`, `description`, `start_date`, `end_date`, `discount_amount`, etc. |
| `added_users_100.csv` | User imports | See file header for the expected columns |

**Rules**
- Leave a column blank if no data is needed (the script will skip it).  
- Do not change column names.  
- Add your rows under the header row.  
- Keep dates in `MM/DD/YYYY` format (e.g., `05/02/2025`).  
- For promo codes, end the sheet with a blank `promo_code` row—the script stops there.

### Shepherd Insurance Gift Cards (auto CSV)

When you run `python giftcard_automation_shp.py`, the script now:

1. Prompts you for the request details (quantity, value, dates, spending account, label prefix, etc.).
2. Generates random 6-letter codes and builds the `giftcard_import.csv` file for you.
3. Saves a copy to `backend/data/` (for the automation) and another copy on your Desktop with a timestamp.
4. Lets you stop after reviewing the Desktop CSV. If you continue, the script opens Chrome and performs the import automatically.

> **Note:** Other stores still expect you to prep the CSV manually (for now). Shepherd is our pilot for the new flow.

---

## 4. Run a Script
1. Open PowerShell.  
2. Go to the script folder:
   ```
   cd C:\Users\<your name>\apps\giftcard_automation\backend\scripts
   ```
3. Run the script you need (examples below).  
4. Chrome will launch—stay hands-off unless the script tells you to confirm something.  
5. Review each on-screen prompt, press Enter to continue, and repeat until complete.

| Store / Task | Script to run |
|--------------|---------------|
| Trane Supply promos | `python promo_automation_tspy.py` |
| Generic gift cards | `python giftcard_automation.py` |
| NS gift cards | `python giftcard_automation_ns.py` |
| RA gift cards | `python giftcard_automation_ra.py` |
| SHP gift cards | `python giftcard_automation_shp.py` |
| Tours gift cards | `python giftcard_automation_tours.py` |
| VBS gift cards | `python giftcard_automation_vbs.py` |
| Virtual gift cards | `python giftcard_automation_virt.py` |
| Other stores | Ask the team which script to use |

> **Tip:** You can keep PowerShell open after a run. Just edit the CSV, save, and run the script again.

---

## 5. Common Prompts & Messages
- **“Confirm the page is loaded correctly”** – visually check the store page, then press Enter.  
- **“Row X entered. Review before continuing.”** – verify the form looks right. Press Enter to submit.  
- **“Retrying button click…”** – the script will try again automatically. No action needed.  
- **“Reached end of data”** – the run is finished and the browser will close.

> **Need to stop the script early?** Press `Ctrl + C` in the PowerShell window. Chrome may stay open—just close it manually and the script will exit.

---

## 6. Troubleshooting
| Issue | Try This |
|-------|----------|
| Browser stuck or crashes | Close Chrome manually, reopen PowerShell, re-run the script |
| Script can’t find a field | Check that the CSV header names match exactly; confirm you are on the right admin tab |
| Login fails | Confirm credentials still work manually. If password changed, update the script or ask for help |
| PowerShell says “python not found” | Install Python from python.org or ask IT |
| Strange behavior after a website update | Stop the script and contact JR with the store name and screenshot |

---

## 7. Need Help?
- Slack: `#automation-support`  
- Email: jr@yourteam.com  
- When reporting an issue, include the script name, store, and the last message you saw in PowerShell.

Thanks for helping keep the webstores current. Run things one step at a time and reach out whenever something feels off. We've got this. 💪
