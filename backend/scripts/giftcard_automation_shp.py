from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import os
import random
import string
import sys
from datetime import datetime

CSV_FILE = "C:/Users/JRakosky/apps/giftcard_automation/backend/data/giftcard_import.csv"


def prompt_positive_int(message: str) -> int:
    while True:
        response = input(message).strip()
        if not response:
            print("Please enter a number.")
            continue
        if response.isdigit():
            count = int(response)
            if count > 0:
                return count
        print("Please enter a whole number greater than zero.")


def prompt_money(message: str) -> str:
    while True:
        response = input(message).strip()
        if not response:
            print("A value is required.")
            continue
        try:
            amount = float(response)
            if amount <= 0:
                print("Value must be greater than zero.")
                continue
            if amount.is_integer():
                return str(int(amount))
            return f"{amount:.2f}".rstrip("0").rstrip(".")
        except ValueError:
            print("Enter a numeric amount (for example 250 or 125.50).")


def prompt_date(message: str, allow_blank: bool = False) -> str:
    while True:
        response = input(message).strip()
        if allow_blank and response == "":
            return ""
        for fmt in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
            try:
                return datetime.strptime(response, fmt).strftime("%m/%d/%Y")
            except ValueError:
                continue
        print("Use YYYY-MM-DD or MM/DD/YYYY.")


def prompt_non_empty(message: str) -> str:
    while True:
        response = input(message).strip()
        if response:
            return response
        print("This field is required.")


def generate_codes(quantity: int, length: int = 6) -> list[str]:
    codes = set()
    while len(codes) < quantity:
        codes.add("".join(random.choices(string.ascii_uppercase, k=length)))
    return sorted(codes)


def collect_inputs() -> dict:
    while True:
        print("\n--- Gift Card Request ---")
        store = input("Store code (enter for SHP): ").strip().upper() or "SHP"

        request_type = input("Request type (gift card/promo): ").strip().lower()
        if request_type not in {"gift", "gift card", "gift-card"}:
            print("Promo automation coming soon. For now choose 'gift card'.")
            continue

        quantity = prompt_positive_int("How many codes are needed? ")
        value = prompt_money("Gift card value (same for all cards): ")
        available_on = prompt_date("Available On date (YYYY-MM-DD or MM/DD/YYYY): ")
        expiration = prompt_date("Expiration date (leave blank for no expiration): ", allow_blank=True)
        spending_account = prompt_non_empty("Spending account definition (exact dropdown text): ")
        descriptor = input("Name/label prefix (optional, e.g., 'VB Spine Gift Card'): ").strip()

        print("\nPlease confirm:")
        print(f"- Store: {store}")
        print(f"- Quantity: {quantity}")
        print(f"- Value: {value}")
        print(f"- Available On: {available_on}")
        print(f"- Expiration: {expiration or 'None'}")
        print(f"- Spending Account Definition: {spending_account}")
        print(f"- Name/Label Prefix: {descriptor or 'None'}")

        confirm = input("Is everything correct? (y/n): ").strip().lower()
        if confirm in {"y", "yes"}:
            return {
                "store": store,
                "quantity": quantity,
                "value": value,
                "available_on": available_on,
                "expiration": expiration,
                "spending_account": spending_account,
                "descriptor": descriptor,
            }
        print("Let's try again.\n")


def build_giftcard_dataframe(params: dict) -> pd.DataFrame:
    codes = generate_codes(params["quantity"])
    rows = []
    for code in codes:
        value_display = params["value"]
        if params["descriptor"]:
            name = f"{params['descriptor']} - {code} - {value_display}"
        else:
            name = f"{code} - {value_display}"
        label = f"{code} - {value_display}"
        rows.append(
            {
                "code": code,
                "name": name,
                "label": label,
                "spending_account_definition": params["spending_account"],
                "available_on": params["available_on"],
                "available_until": params["expiration"],
                "balance": params["value"],
            }
        )
    df = pd.DataFrame(rows)
    return df


def save_csv_files(df: pd.DataFrame, store: str) -> str:
    df.to_csv(CSV_FILE, index=False)
    desktop_dir = os.path.join(os.path.expanduser("~"), "Desktop")
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    desktop_filename = f"giftcards_{store.lower()}_{timestamp}.csv"
    desktop_path = os.path.join(desktop_dir, desktop_filename)
    try:
        df.to_csv(desktop_path, index=False)
        print(f"✅ CSV copied to Desktop: {desktop_filename}")
    except Exception as exc:
        print(f"⚠️ Could not copy to Desktop ({exc}). The data file is still ready in backend/data/.")
    return desktop_path


def wait_for_user_confirmation():
    proceed = input("Press Enter to continue with the import, or type 'exit' to stop here: ").strip().lower()
    if proceed in {"exit", "quit", "q", "n", "no"}:
        print("🚫 Automation cancelled before browser import.")
        sys.exit(0)


def locate_search_box(driver: webdriver.Chrome):
    selectors = [
        (By.XPATH, '/html/body/section/div[2]/div[1]/div[1]/div[1]/div[1]/div/div/div/div/div/div[2]/div/div[2]/div/div/input'),
        (By.XPATH, '//*[@id="1763001663774-grid-container"]/div[1]/div/div/div/div/div/div[2]/div/div[2]/div/div/input'),
        (By.CSS_SELECTOR, "div.k-grid-toolbar input.k-textbox"),
        (By.CSS_SELECTOR, "div.k-grid-toolbar input[type='search']"),
        (By.CSS_SELECTOR, "input[placeholder*='Search']"),
        (By.CSS_SELECTOR, "input[aria-label*='Search']"),
        (By.CSS_SELECTOR, "input.ui-grid-filter-input"),
    ]
    for by, value in selectors:
        try:
            return WebDriverWait(driver, 8).until(EC.element_to_be_clickable((by, value)))
        except Exception:
            continue
    return None


def run_browser_automation(df: pd.DataFrame):
    # Open the browser
    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://admin.proformaprostores.com/")

    # Wait for page load
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.TAG_NAME, "body")))

    # Login
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="UserName"]'))).send_keys("proformaQ55admin")
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Password"]'))).send_keys("HKqArb")
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="login"]/fieldset/section[3]/button'))).click()

    # Navigate to Purchasing Organization
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="nav_manager_purchasingorganization"]/span'))).click()

    # Search for Shepherd Insurance
    search_box = locate_search_box(driver)
    if search_box:
        search_box.click()
        try:
            search_box.clear()
        except Exception:
            pass
        search_box.send_keys("Shepherd Insurance")

        # Allow results to load
        time.sleep(3)
        try:
            WebDriverWait(driver, 10).until(
                EC.element_to_be_clickable((By.XPATH, "//a[contains(normalize-space(.), 'Shepherd Insurance')]"))
            ).click()
        except Exception:
            print("⚠️ Could not click Shepherd Insurance automatically. Click it manually, then press Enter.")
            input()
    else:
        print("⚠️ Could not locate the search box automatically.")
        print("Please navigate to Shepherd Insurance manually.")
        input("When you are on the Shepherd Insurance detail page, press Enter to continue...")

    # PAUSE before continuing in case navigation was manual
    print("✅ Confirm the Shepherd Insurance page is loaded correctly. Press Enter to continue...")
    input()

    # Open Gift Cards Tab
    WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ui-id-13"]'))).click()

    # Click Create Button
    create_button_xpath = "/html/body/section/div[2]/div[13]/div/div/div[2]/span/button[1]"
    create_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, create_button_xpath)))
    driver.execute_script("arguments[0].scrollIntoView();", create_button)
    time.sleep(1)
    create_button.click()

    df = df.fillna("")

    # Loop through CSV Data
    for index, row in df.iterrows():
        code_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="GiftCard_Code"]')))
        code_field.clear()
        code_field.send_keys(str(row["code"]))

        name_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SpendingAccount_Name"]')))
        name_field.clear()
        name_field.send_keys(str(row["name"]))

        label_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SpendingAccount_Label"]')))
        label_field.clear()
        label_field.send_keys(str(row["label"]))

        # Select Spending Account Definition
        dropdown = WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SelectedSpendingAccountDefinitionId"]')))
        time.sleep(1)  # Give the dropdown a beat to populate
        Select(dropdown).select_by_visible_text(str(row["spending_account_definition"]))

        # Enter Dates (Close Date Picker Before Clicking Add)
        available_on_xpath = '//*[@id="availableOnDate"]'
        available_until_xpath = '//*[@id="availableUntilDate"]'

        available_on_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, available_on_xpath)))
        available_on_field.clear()
        available_on_field.send_keys(str(row["available_on"]))

        available_until_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, available_until_xpath)))
        available_until_field.clear()
        if str(row["available_until"]).strip():
            available_until_field.send_keys(str(row["available_until"]))

        # Click outside the date picker to close it
        driver.find_element(By.XPATH, '//*[@id="GiftCard_Code"]').click()
        time.sleep(1)

        # Enter Balance
        balance_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SpendingAccount_Balance"]')))
        balance_field.clear()
        balance_field.send_keys(str(row["balance"]))

        if (index + 1) % 10 == 0 or index == len(df) - 1:
            print(f"✅ {index + 1} rows prepared. Review in the browser before continuing.")
            input("Press Enter to continue...")

        # Click Add Button (Ensure Visibility and Clickability)
        add_button_xpath = '/html/body/section/form/div[2]/button'
        add_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, add_button_xpath)))
        driver.execute_script("arguments[0].scrollIntoView();", add_button)
        time.sleep(1)
        try:
            add_button.click()
        except Exception:
            driver.execute_script("arguments[0].click();", add_button)
        time.sleep(3)

        # Click Back Button
        back_button_xpath = '//*[@id="tabs-1"]/form/div/a[2]'
        back_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, back_button_xpath)))
        driver.execute_script("arguments[0].scrollIntoView();", back_button)
        time.sleep(1)
        back_button.click()

        # Click Create for next row
        if index != len(df) - 1:
            create_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, create_button_xpath)))
            driver.execute_script("arguments[0].scrollIntoView();", create_button)
            time.sleep(1)
            create_button.click()

    print("✅ Gift Cards Process Completed Successfully!")

    # Close browser
    driver.quit()


def main():
    params = collect_inputs()
    df = build_giftcard_dataframe(params)
    save_csv_files(df, params["store"])
    print(f"✅ CSV ready at: {CSV_FILE}")
    wait_for_user_confirmation()
    run_browser_automation(df)


if __name__ == "__main__":
    main()