from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open Chrome
driver = webdriver.Chrome()
driver.get("https://www.amazon.com/")
time.sleep(3)  # Wait for page to load

# Search for "laptop"
driver.find_element(By.ID, "twotabsearchtextbox").send_keys("laptop")
driver.find_element(By.ID, "nav-search-submit-button").click()
time.sleep(5)  # Wait for results page

# Check if any laptops are found
results = driver.find_elements(By.XPATH, "//h2/a/span")

if results:
    print("Laptop found.")
else:
    print("No laptop found.")

# Close browser
driver.quit()



