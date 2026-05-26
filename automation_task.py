from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Open Chrome Browser
driver = webdriver.Chrome()

# Maximize Browser
driver.maximize_window()

# =========================================
# Positive Test Case - Valid Login
# =========================================

driver.get("https://www.saucedemo.com/")

time.sleep(2)

# Enter Valid Username
driver.find_element(By.ID, "user-name").send_keys("standard_user")

time.sleep(2)

# Enter Valid Password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

time.sleep(2)

# Click Login Button
driver.find_element(By.ID, "login-button").click()

time.sleep(5)

# Verify Successful Login
assert "inventory.html" in driver.current_url

print("Valid Login Test Passed")

# =========================================
# Negative Test Case - Invalid Credentials
# =========================================

driver.get("https://www.saucedemo.com/")

time.sleep(2)

# Enter Wrong Username
driver.find_element(By.ID, "user-name").send_keys("wrong_user")

time.sleep(2)

# Enter Wrong Password
driver.find_element(By.ID, "password").send_keys("wrong_pass")

time.sleep(2)

# Click Login Button
driver.find_element(By.ID, "login-button").click()

time.sleep(5)

# Capture Error Message
error = driver.find_element(By.TAG_NAME, "h3").text

# Verify Error Message
assert "Epic sadface" in error

print("Invalid Login Test Passed")

# =========================================
# Negative Test Case - Empty Fields
# =========================================

driver.get("https://www.saucedemo.com/")

time.sleep(2)

# Click Login Without Entering Data
driver.find_element(By.ID, "login-button").click()

time.sleep(5)

# Capture Error Message
error = driver.find_element(By.TAG_NAME, "h3").text

# Verify Error Message
assert "Username is required" in error

print("Empty Field Test Passed")

# =========================================
# Negative Test Case - Locked Out User
# =========================================

driver.get("https://www.saucedemo.com/")

time.sleep(2)

# Enter Locked Username
driver.find_element(By.ID, "user-name").send_keys("locked_out_user")

time.sleep(2)

# Enter Password
driver.find_element(By.ID, "password").send_keys("secret_sauce")

time.sleep(2)

# Click Login Button
driver.find_element(By.ID, "login-button").click()

time.sleep(5)

# Capture Error Message
error = driver.find_element(By.TAG_NAME, "h3").text

# Verify Locked User Error
assert "locked out" in error

print("Locked Out User Test Passed")

# =========================================
# Close Browser
# =========================================

time.sleep(5)

driver.quit()