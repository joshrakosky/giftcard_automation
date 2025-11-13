from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import pandas as pd
import time

# Load product data from CSV
csv_file = "C:/Users/JRakosky/apps/gitcard_automation/backend/data/giftcard_import.csv"
df = pd.read_csv(csv_file)

# Open the browser
driver = webdriver.Chrome()
login_url = "https://admin.proformaprostores.com/"
driver.get(login_url)

time.sleep(3)  # Wait for page load

# Login credentials
username_xpath = "//*[@id="UserName"]"
password_xpath = "//*[@id="Password"]"
login_button_xpath = "//*[@id="login"]/fieldset/section[3]/button"

# Enter login details
driver.find_element(By.XPATH, username_xpath).send_keys("proformaQ55admin")
driver.find_element(By.XPATH, password_xpath).send_keys("HKqArb")
driver.find_element(By.XPATH, login_button_xpath).click()

time.sleep(5)  # Wait for login

# Navigate to Purchasing Organization
nav_xpath = "//*[@id="nav_manager_purchasingorganization"]/span"
driver.find_element(By.XPATH, nav_xpath).click()
time.sleep(5)




# Navigate to Purchasing Organization
nav_xpath = "//*[@id="nav_manager_purchasingorganization"]/span"
driver.find_element(By.XPATH, nav_xpath).click()
time.sleep(5)




# Keep browser open
