from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

options = Options()

# Use real Chrome profile (already logged in)
options.add_argument("--user-data-dir=/home/rispa/.config/google-chrome")
options.add_argument("--profile-directory=Default")

# Required on Linux to avoid DevToolsActivePort crash
options.add_argument("--no-sandbox")
options.add_argument("--disable-dev-shm-usage")

driver = webdriver.Chrome(options=options)
driver.get("https://x.com/home")
driver.maximize_window()

WebDriverWait(driver, 30).until(
    EC.presence_of_element_located((By.XPATH, "//a[@aria-label='Profile']"))
)

print("✅ Logged in via existing Chrome session")

time.sleep(5)
