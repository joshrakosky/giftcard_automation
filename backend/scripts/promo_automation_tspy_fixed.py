from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import os

# Load promotion data from CSV
csv_file = "C:/Users/JRakosky/apps/giftcard_automation/backend/data/promo_import.csv"
df = pd.read_csv(csv_file)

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

# Search for Trane Supply
search_box = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, '/html/body/section/div[2]/div[1]/div[1]/div[1]/div[1]/div/div/div/div/div/div[2]/div/div[2]/div/div/input')))
search_box.click()
search_box.send_keys("Trane Supply")

# Wait for search results to fully load before proceeding
time.sleep(3)  # 🔹 Added 3-second delay to ensure the correct search result is displayed

# PAUSE before clicking details to confirm it's the correct page
print("✅ Confirm the Trane Supply page is loaded correctly. Press Enter to continue...")
input()

# Click Correct Trane Supply Details
WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '/html/body/section/div[2]/div[1]/div[1]/div[1]/div[2]/div/div/div/div[5]/ul/li[1]/a'))).click()

# Open Promotions Tab
WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '/html/body/section/div[2]/ul/li[11]/a'))).click()

# Click Create Button
create_button_xpath = "/html/body/section/div[2]/div[11]/div/div/div[2]/span/button[1]"
create_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, create_button_xpath)))
driver.execute_script("arguments[0].scrollIntoView();", create_button)
time.sleep(1)
create_button.click()

# Helper function to find field by multiple methods
def find_field_by_multiple_methods(field_name, field_type="input"):
    """Try to find a field using multiple identification methods"""
    possible_ids = [
        field_name,
        field_name.lower(),
        field_name.upper(),
        field_name.replace("_", ""),
        field_name.replace("_", "-"),
        field_name.replace("_", "").lower(),
        field_name.replace("_", "").upper()
    ]
    
    # Try by ID first
    for field_id in possible_ids:
        try:
            if field_type == "select":
                field = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, f'//select[@id="{field_id}"]')))
            else:
                field = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, f'//input[@id="{field_id}"]')))
            print(f"✅ Found {field_name} field with ID: {field_id}")
            return field
        except:
            continue
    
    # Try by name attribute
    try:
        if field_type == "select":
            field = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, f'//select[@name="{field_name}"]')))
        else:
            field = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, f'//input[@name="{field_name}"]')))
        print(f"✅ Found {field_name} field by name attribute")
        return field
    except:
        pass
    
    # Try by placeholder text
    try:
        field = WebDriverWait(driver, 2).until(EC.presence_of_element_located((By.XPATH, f'//input[@placeholder="{field_name}"]')))
        print(f"✅ Found {field_name} field by placeholder")
        return field
    except:
        pass
    
    print(f"❌ Could not find {field_name} field")
    return None

# Loop through CSV Data
for index, row in df.iterrows():
    print(f"Processing promotion {index + 1}: {row['promo_code']}")
    
    # Promotion Details Section
    if pd.notna(row['promo_code']) and row['promo_code'] != '':
        promo_field = find_field_by_multiple_methods("PromoCode")
        if promo_field:
            promo_field.clear()
            promo_field.send_keys(str(row['promo_code']))
    
    if pd.notna(row['label']) and row['label'] != '':
        label_field = find_field_by_multiple_methods("Label")
        if label_field:
            label_field.clear()
            label_field.send_keys(str(row['label']))
    
    if pd.notna(row['description']) and row['description'] != '':
        desc_field = find_field_by_multiple_methods("Description")
        if desc_field:
            desc_field.clear()
            desc_field.send_keys(str(row['description']))
    
    if pd.notna(row['source_unique_id']) and row['source_unique_id'] != '':
        source_field = find_field_by_multiple_methods("SourceUniqueId")
        if source_field:
            source_field.clear()
            source_field.send_keys(str(row['source_unique_id']))
    
    # Date fields
    if pd.notna(row['start_date']) and row['start_date'] != '':
        start_field = find_field_by_multiple_methods("StartDate")
        if start_field:
            start_field.clear()
            start_field.send_keys(str(row['start_date']))
    
    if pd.notna(row['end_date']) and row['end_date'] != '':
        end_field = find_field_by_multiple_methods("EndDate")
        if end_field:
            end_field.clear()
            end_field.send_keys(str(row['end_date']))
    
    # Numeric fields
    if pd.notna(row['minimum_purchase']) and row['minimum_purchase'] != '':
        min_field = find_field_by_multiple_methods("MinimumPurchase")
        if min_field:
            min_field.clear()
            min_field.send_keys(str(row['minimum_purchase']))
    
    if pd.notna(row['sort_order']) and row['sort_order'] != '':
        sort_field = find_field_by_multiple_methods("SortOrder")
        if sort_field:
            sort_field.clear()
            sort_field.send_keys(str(row['sort_order']))
    
    # Checkboxes
    if pd.notna(row['valid_with_other_promos']) and row['valid_with_other_promos']:
        valid_field = find_field_by_multiple_methods("ValidWithOtherPromos")
        if valid_field and not valid_field.is_selected():
            valid_field.click()
    
    if pd.notna(row['active']) and row['active']:
        active_field = find_field_by_multiple_methods("Active")
        if active_field and not active_field.is_selected():
            active_field.click()
    
    # Redemption Details Section
    if pd.notna(row['redeem_type']) and row['redeem_type'] != '':
        redeem_field = find_field_by_multiple_methods("RedeemType", "select")
        if redeem_field:
            try:
                Select(redeem_field).select_by_visible_text(str(row['redeem_type']))
            except:
                print(f"⚠️ Could not select '{row['redeem_type']}' in RedeemType dropdown")
    
    if pd.notna(row['redeem_tracking_behavior']) and row['redeem_tracking_behavior'] != '':
        tracking_field = find_field_by_multiple_methods("RedeemTrackingBehavior", "select")
        if tracking_field:
            try:
                Select(tracking_field).select_by_visible_text(str(row['redeem_tracking_behavior']))
            except:
                print(f"⚠️ Could not select '{row['redeem_tracking_behavior']}' in RedeemTrackingBehavior dropdown")
    
    if pd.notna(row['redeem_tracking_period']) and row['redeem_tracking_period'] != '':
        period_field = find_field_by_multiple_methods("RedeemTrackingPeriod", "select")
        if period_field:
            try:
                Select(period_field).select_by_visible_text(str(row['redeem_tracking_period']))
            except:
                print(f"⚠️ Could not select '{row['redeem_tracking_period']}' in RedeemTrackingPeriod dropdown")
    
    if pd.notna(row['redeem_limit']) and row['redeem_limit'] != '':
        limit_field = find_field_by_multiple_methods("RedeemLimit")
        if limit_field:
            limit_field.clear()
            limit_field.send_keys(str(row['redeem_limit']))
    
    # Discount Details Section
    if pd.notna(row['discount_type']) and row['discount_type'] != '':
        discount_type_field = find_field_by_multiple_methods("DiscountType", "select")
        if discount_type_field:
            try:
                Select(discount_type_field).select_by_visible_text(str(row['discount_type']))
            except:
                print(f"⚠️ Could not select '{row['discount_type']}' in DiscountType dropdown")
    
    if pd.notna(row['discount_amount']) and row['discount_amount'] != '':
        amount_field = find_field_by_multiple_methods("DiscountAmount")
        if amount_field:
            amount_field.clear()
            amount_field.send_keys(str(row['discount_amount']))
    
    # Apply Discount To checkboxes
    if pd.notna(row['apply_to_product']) and row['apply_to_product']:
        product_field = find_field_by_multiple_methods("ApplyToProduct")
        if product_field and not product_field.is_selected():
            product_field.click()
    
    if pd.notna(row['apply_to_shipping']) and row['apply_to_shipping']:
        shipping_field = find_field_by_multiple_methods("ApplyToShipping")
        if shipping_field and not shipping_field.is_selected():
            shipping_field.click()
    
    if pd.notna(row['apply_to_handling']) and row['apply_to_handling']:
        handling_field = find_field_by_multiple_methods("ApplyToHandling")
        if handling_field and not handling_field.is_selected():
            handling_field.click()
    
    if pd.notna(row['apply_to_tax']) and row['apply_to_tax']:
        tax_field = find_field_by_multiple_methods("ApplyToTax")
        if tax_field and not tax_field.is_selected():
            tax_field.click()
    
    print(f"✅ Promotion {index + 1} data entered. Review before continuing.")
    input("Press Enter to continue...")
    
    # Click Add Button
    add_button_xpath = '/html/body/section/form/div[4]/button'
    add_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, add_button_xpath)))
    driver.execute_script("arguments[0].scrollIntoView();", add_button)
    time.sleep(1)
    try:
        add_button.click()
    except:
        driver.execute_script("arguments[0].click();", add_button)
    time.sleep(3)
    
    # Click Back Button (Ensure Visibility and Clickability)
    back_button_xpath = '//*[@id="tabs-1"]/form/div/a[2]'
    attempt = 0

    while attempt < 3:
        try:
            # Re-locate the back button each time to prevent stale element errors
            back_button = WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, back_button_xpath)))

            # Ensure the button is in view
            driver.execute_script("arguments[0].scrollIntoView();", back_button)
            time.sleep(1)

            # Click the button
            back_button.click()
            print("✅ Back Button Clicked Successfully")
            break  # Exit loop on success
        except:
            print(f"⚠️ Retrying Back button click, attempt {attempt + 1}...")
            attempt += 1
            time.sleep(2)
    else:
        print("❌ Failed to click Back button after multiple attempts. Skipping row.")
        continue

    # Click Create for next row (Ensure Visibility and Clickability)
    create_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, create_button_xpath)))
    driver.execute_script("arguments[0].scrollIntoView();", create_button)
    time.sleep(1)
    try:
        create_button.click()
    except:
        driver.execute_script("arguments[0].click();", create_button)

print("✅ Promo Codes Process Completed Successfully!")

# Close browser
driver.quit()
