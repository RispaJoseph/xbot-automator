from selenium import webdriver
import pickle
import time

driver = webdriver.Chrome()
driver.get("https://x.com/")
driver.maximize_window()

print("👉 Please log in manually in the browser.")
print("👉 After you see your X home page, come back here.")
input("Press ENTER here to save cookies...")

# Save cookies
with open("cookies.pkl", "wb") as f:
    pickle.dump(driver.get_cookies(), f)

print("✅ Cookies saved successfully!")

time.sleep(2)
driver.quit()