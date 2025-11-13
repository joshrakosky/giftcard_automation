from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time
import os

# Load product data from CSV
csv_file = "C:/Users/JRakosky/apps/giftcard_automation/backend/data/giftcard_import.csv"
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

# Search for Ninestar
search_box = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, '/html/body/section/div[2]/div[1]/div[1]/div[1]/div[1]/div/div/div/div/div/div[2]/div/div[2]/div/div/input')))
search_box.click()
search_box.send_keys("Ninestar")

# Wait for search results to fully load before proceeding
time.sleep(3)  # 🔹 Added 3-second delay to ensure the correct search result is displayed

# PAUSE before clicking details to confirm it's the correct page
print("✅ Confirm the Ninestar page is loaded correctly. Press Enter to continue...")
input()

# Click Correct Ninestar Details
WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '/html/body/section/div[2]/div[1]/div[1]/div[1]/div[2]/div/div/div/div[5]/ul/li[1]/a'))).click()

# Open Gift Cards Tab
WebDriverWait(driver, 10).until(EC.element_to_be_clickable((By.XPATH, '//*[@id="ui-id-13"]'))).click()

# Click Create Button
create_button_xpath = "/html/body/section/div[2]/div[13]/div/div/div[2]/span/button[1]"
create_button = WebDriverWait(driver, 15).until(EC.element_to_be_clickable((By.XPATH, create_button_xpath)))
driver.execute_script("arguments[0].scrollIntoView();", create_button)
time.sleep(1)
create_button.click()

# Loop through CSV Data
for index, row in df.iterrows():
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="GiftCard_Code"]'))).send_keys(row['code'])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SpendingAccount_Name"]'))).send_keys(row['name'])
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SpendingAccount_Label"]'))).send_keys(row['label'])
    
    # Select Spending Account Definition
    dropdown = WebDriverWait(driver, 15).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SelectedSpendingAccountDefinitionId"]')))
    time.sleep(3)  # Ensure dropdown loads
    Select(dropdown).select_by_visible_text("NineStar Gift Card")
    
    # Enter Dates (Close Date Picker Before Clicking Add)
    available_on_xpath = '//*[@id="availableOnDate"]'
    available_until_xpath = '//*[@id="availableUntilDate"]'
    
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, available_on_xpath))).clear()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, available_on_xpath))).send_keys(str(row['available_on']))
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, available_until_xpath))).clear()
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, available_until_xpath))).send_keys(str(row['available_until']))
    
    # Click outside the date picker to close it
    driver.find_element(By.XPATH, '//*[@id="GiftCard_Code"]').click()
    time.sleep(1)

    # Enter Balance
    WebDriverWait(driver, 10).until(EC.presence_of_element_located((By.XPATH, '//*[@id="SpendingAccount_Balance"]'))).send_keys(row['balance'])
    
    print(f"✅ Row {index + 1} entered. Review before continuing.")
    input("Press Enter to continue...")
    
    # Click Add Button (Ensure Visibility and Clickability)
    add_button_xpath = '/html/body/section/form/div[2]/button'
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

print("✅ Gift Cards Process Completed Successfully!")

# Close browser
driver.quit()
