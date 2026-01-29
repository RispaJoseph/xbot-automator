import os
import time
from dotenv import load_dotenv
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

load_dotenv() 

username = os.getenv("X_USERNAME")
password = os.getenv("X_PASSWORD")

if not username or not password:
    raise ValueError("X_USERNAME or X_PASSWORD is not set")


driver = webdriver.Chrome()
driver.get("https://x.com/")
driver.maximize_window()


# Click sign_in button
login = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//a[@href='/login']"))
)
login.click()


# Wait for username/email input and enter value
username_input = WebDriverWait(driver, 10).until(
    EC.presence_of_element_located((By.XPATH, "//input[@name='text']"))
)
username_input.send_keys(username)


# Click Next
next_btn = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='Next']/ancestor::button"))
)
next_btn.click()


print("URL after Next:", driver.current_url)
input("Paused – check the screen and press Enter")



# Wait for password screen
WebDriverWait(driver, 20).until(
    EC.presence_of_element_located((By.XPATH, "//span[text()='Enter your password']"))
)


# Locate password input
password_input = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((
        By.XPATH,
        "//input[@type='password' and @autocomplete='current-password']"
    ))
)

# Clear and enter password
password_input.clear()
password_input.send_keys(password)
    
    
# Click Log in
login_btn = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "//span[text()='Log in']/ancestor::button"))
)
login_btn.click()


WebDriverWait(driver, 15).until(
    EC.presence_of_element_located((By.XPATH, "//a[@aria-label='Profile']"))
)