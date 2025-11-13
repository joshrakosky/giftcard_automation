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

# Loop through CSV Data
for index, row in df.iterrows():
    # Check if promo_code is null or empty - if so, end the script
    if pd.isna(row['promo_code']) or row['promo_code'] == '':
        print(f"✅ Reached end of data (null/empty promo_code at row {index + 1}). Script completed successfully!")
        break
    
    print(f"Processing promotion {index + 1}: {row['promo_code']}")
    
    # Promotion Details Section
    if pd.notna(row['promo_code']) and row['promo_code'] != '':
        promo_code_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="PromoCode"]')))
        promo_code_field.clear()
        promo_code_field.send_keys(str(row['promo_code']))
    
    if pd.notna(row['label']) and row['label'] != '':
        label_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Promotion_Label"]')))
        label_field.clear()
        label_field.send_keys(str(row['label']))
    
    if pd.notna(row['description']) and row['description'] != '':
        description_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Promotion_Description"]')))
        description_field.clear()
        description_field.send_keys(str(row['description']))
    
    if pd.notna(row['source_unique_id']) and row['source_unique_id'] != '':
        source_id_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Promotion_SourceUniqueId"]')))
        source_id_field.clear()
        source_id_field.send_keys(str(row['source_unique_id']))
    
    # Date fields
    if pd.notna(row['start_date']) and row['start_date'] != '':
        start_date_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="startDate"]')))
        start_date_field.clear()
        start_date_field.send_keys(str(row['start_date']))
    
    if pd.notna(row['end_date']) and row['end_date'] != '':
        end_date_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="endDate"]')))
        end_date_field.clear()
        end_date_field.send_keys(str(row['end_date']))
    
    # Numeric fields
    if pd.notna(row['minimum_purchase']) and row['minimum_purchase'] != '':
        min_purchase_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="MinimumPurchase"]')))
        min_purchase_field.clear()
        min_purchase_field.send_keys(str(row['minimum_purchase']))
    
    if pd.notna(row['sort_order']) and row['sort_order'] != '':
        sort_order_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Promotion_SortOrder"]')))
        sort_order_field.clear()
        sort_order_field.send_keys(str(row['sort_order']))
    
    # Checkboxes
    if pd.notna(row['valid_with_other_promos']) and row['valid_with_other_promos']:
        valid_promos_checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Promotion_IsValidWithOtherPromotions"]')))
        if not valid_promos_checkbox.is_selected():
            valid_promos_checkbox.click()
    
    if pd.notna(row['active']) and row['active']:
        active_checkbox = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="Promotion_Active"]')))
        if not active_checkbox.is_selected():
            active_checkbox.click()
    
    # Redemption Details Section
    # Redeem Type options: Global Redemption Limit, User Redemption Limit
    if pd.notna(row['redeem_type']) and row['redeem_type'] != '':
        redeem_type_dropdown = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="redeemType"]')))
        Select(redeem_type_dropdown).select_by_visible_text(str(row['redeem_type']))
    
    # Redeem Tracking Behavior options: Track at Order Level, Track at Line Level, Track at Unit Level
    if pd.notna(row['redeem_tracking_behavior']) and row['redeem_tracking_behavior'] != '':
        tracking_behavior_dropdown = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="redeemTrackingBehavior"]')))
        Select(tracking_behavior_dropdown).select_by_visible_text(str(row['redeem_tracking_behavior']))
    
    # Redeem Tracking Period options: Daily, Weekly, Monthly, Quarterly, Yearly, Forever
    if pd.notna(row['redeem_tracking_period']) and row['redeem_tracking_period'] != '':
        tracking_period_dropdown = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="redeemTrackingPeriod"]')))
        Select(tracking_period_dropdown).select_by_visible_text(str(row['redeem_tracking_period']))
    
    if pd.notna(row['redeem_limit']) and row['redeem_limit'] != '':
        redeem_limit_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="RedeemLimit"]')))
        redeem_limit_field.clear()
        # Convert to integer to avoid decimal issues
        redeem_limit_value = int(float(row['redeem_limit'])) if row['redeem_limit'] != '' else 0
        redeem_limit_field.send_keys(str(redeem_limit_value))
    
    # Discount Details Section
    # Discount Type options: Flat Amount Per Order, Percentage of Order
    if pd.notna(row['discount_type']) and row['discount_type'] != '':
        discount_type_dropdown = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="discountType"]')))
        Select(discount_type_dropdown).select_by_visible_text(str(row['discount_type']))
    
    if pd.notna(row['discount_amount']) and row['discount_amount'] != '':
        discount_amount_field = WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="DiscountAmount"]')))
        discount_amount_field.clear()
        discount_amount_field.send_keys(str(row['discount_amount']))
    
    # Apply Discount To checkboxes - with dynamic ID detection
    print("🔍 Setting Apply Discount To checkboxes...")
    
    # Find all checkboxes with the specific name pattern
    all_discount_checkboxes = driver.find_elements(By.XPATH, "//input[@name='PostedApplyDiscountTypes.ApplyDiscountToTypeIds']")
    print(f"📋 Found {len(all_discount_checkboxes)} discount checkboxes")
    
    # Map checkboxes by their values
    checkbox_map = {}
    for checkbox in all_discount_checkboxes:
        value = checkbox.get_attribute("value")
        checkbox_map[value] = checkbox
        print(f"  - Value: {value}, ID: {checkbox.get_attribute('id')}")
    
    # Set checkboxes based on their values (from debug: 1=Product, 2=Shipping, 3=Handling, 4=Tax)
    if pd.notna(row['apply_to_product']) and row['apply_to_product']:
        try:
            if '1' in checkbox_map:
                product_checkbox = checkbox_map['1']
                if not product_checkbox.is_selected():
                    driver.execute_script("arguments[0].checked = true;", product_checkbox)
                    print("✅ Product checkbox (value=1) set via JavaScript")
                else:
                    print("✅ Product checkbox already selected")
            else:
                print("⚠️ Product checkbox (value=1) not found")
        except Exception as e:
            print(f"⚠️ Could not set Product checkbox: {e}")
    
    if pd.notna(row['apply_to_shipping']) and row['apply_to_shipping']:
        try:
            if '2' in checkbox_map:
                shipping_checkbox = checkbox_map['2']
                if not shipping_checkbox.is_selected():
                    driver.execute_script("arguments[0].checked = true;", shipping_checkbox)
                    print("✅ Shipping checkbox (value=2) set via JavaScript")
                else:
                    print("✅ Shipping checkbox already selected")
            else:
                print("⚠️ Shipping checkbox (value=2) not found")
        except Exception as e:
            print(f"⚠️ Could not set Shipping checkbox: {e}")
    
    if pd.notna(row['apply_to_handling']) and row['apply_to_handling']:
        try:
            if '3' in checkbox_map:
                handling_checkbox = checkbox_map['3']
                if not handling_checkbox.is_selected():
                    driver.execute_script("arguments[0].checked = true;", handling_checkbox)
                    print("✅ Handling checkbox (value=3) set via JavaScript")
                else:
                    print("✅ Handling checkbox already selected")
            else:
                print("⚠️ Handling checkbox (value=3) not found")
        except Exception as e:
            print(f"⚠️ Could not set Handling checkbox: {e}")
    
    if pd.notna(row['apply_to_tax']) and row['apply_to_tax']:
        try:
            if '4' in checkbox_map:
                tax_checkbox = checkbox_map['4']
                if not tax_checkbox.is_selected():
                    driver.execute_script("arguments[0].checked = true;", tax_checkbox)
                    print("✅ Tax checkbox (value=4) set via JavaScript")
                else:
                    print("✅ Tax checkbox already selected")
            else:
                print("⚠️ Tax checkbox (value=4) not found")
        except Exception as e:
            print(f"⚠️ Could not set Tax checkbox: {e}")
    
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
        continue  # Correctly inside the loop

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
