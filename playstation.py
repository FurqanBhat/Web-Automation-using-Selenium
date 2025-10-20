from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
import time
import random, string

# Launch browser
driver = uc.Chrome()
driver.get("https://www.playstation.com/")

wait = WebDriverWait(driver, 35)

# --- Step 1: Click the Sign-In button ---
signin_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-qa="web-toolbar#signin-button"]'))
)
signin_button.click()

# --- Step 2: Click "Create an Account" ---
create_account_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-qa="button-secondary"]'))
)
create_account_button.click()

# --- Step 3: Click the actual "Create an Account" confirmation ---
confirm_create_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[aria-label="Create an Account"]'))
)
confirm_create_button.click()

# --- Step 4: Select a country ---
select_element = wait.until(
    EC.visibility_of_element_located((By.CSS_SELECTOR, 'select[name="country-name"]'))
)
select = Select(select_element)
select.select_by_visible_text("Turkey")

# Optional: wait for any loading overlay to disappear
try:
    wait.until(EC.invisibility_of_element_located((By.ID, "loading")))
except:
    pass  # Some pages skip this overlay; ignore it if not found

# --- Step 5: Click Next ---
next_button = wait.until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-dqa-button="next"]'))
)
next_button.click()


#DATE OF BIRTH
# Set Day, Month, Year via JS
driver.execute_script('document.querySelector("select[name=\'bday-day\']").value = "1";')
driver.execute_script('document.querySelector("select[name=\'bday-month\']").value = "1";')
driver.execute_script('document.querySelector("select[name=\'bday-year\']").value = "2000";')

# Trigger change event so JS notices
driver.execute_script('''var event = new Event('change', { bubbles: true }); 
document.querySelector("select[name='bday-day']").dispatchEvent(event);
document.querySelector("select[name='bday-month']").dispatchEvent(event);
document.querySelector("select[name='bday-year']").dispatchEvent(event);''')


# --- Next button ---
next_button = wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button[data-dqa-button="next"]')))
next_button.click()

# Email
email_input = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "ember103"))
)
email_input.click()
email_input.send_keys("hioj38af3dfa93@gmail.com")

# Password
password_input = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.ID, "ember107"))
)
password_input.click()
password_input.send_keys("Pa7n6VW0Z26G")

# Re-enter Password (inside div wrapper)
re_password_input = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "div.textfield-input-wrapper input#ember114"))
)
re_password_input.click()
re_password_input.send_keys("Pa7n6VW0Z26G")

# Click Next button
next_button = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.next-button"))
)
next_button.click()

#ADDRESS
city_input = WebDriverWait(driver, 20).until(
    EC.visibility_of_element_located((By.ID, "ember135"))  # City field
)
city_input.click()
city_input.send_keys("j9uhadsf")
state_input = WebDriverWait(driver, 20).until(
    EC.visibility_of_element_located((By.ID, "ember137"))
)
state_input.click()
state_input.send_keys("SomeState")

postal_input = WebDriverWait(driver, 20).until(
    EC.visibility_of_element_located((By.ID, "ember139"))
)
postal_input.click()
postal_input.send_keys("12345")


next_button = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.next-button[data-dqa-button='next']"))
)
next_button.click()

#PROFILE
# Wait for input box and click to activate it
# Step 1: Click the Online ID input box to trigger suggestions
online_id_input = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "input[title='Online ID']"))
)
online_id_input.click()

# Step 2: Wait until suggestions appear
WebDriverWait(driver, 20).until(
    EC.presence_of_all_elements_located((By.CSS_SELECTOR, "button[data-dqa-button='onlineId'] span"))
)

# Step 3: Fetch all suggestions and print them
suggestions = driver.find_elements(By.CSS_SELECTOR, "button[data-dqa-button='onlineId'] span")
available_suggestions = [s.text for s in suggestions]
print("Available suggestions:", available_suggestions)

# Step 4: Select a random one
chosen = random.choice(suggestions)
print("Chosen username:", chosen.text)
chosen.click()
random_first_name = ''.join(random.choices(string.ascii_lowercase, k=8))

# Wait for the 'First Name' input and fill it
first_name_input = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.NAME, "given-name"))
)
first_name_input.click()
first_name_input.send_keys(random_first_name)

random_last_name = ''.join(random.choices(string.ascii_lowercase, k=8))

# Wait for the 'Last Name' input element to become visible
last_name_input = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.NAME, "family-name"))
)
last_name_input.click()
last_name_input.send_keys(random_last_name)



next_button = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable((By.CSS_SELECTOR, "button.next-button[data-dqa-button='next']"))
)
next_button.click()

#CREATE AN ACCOUNT
# Wait for the button to become clickable
agree_button = WebDriverWait(driver, 20).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[.//span[normalize-space()='Agree and Create Account']]")
    )
)
agree_button.click()

#FINAL OK
ok_button = WebDriverWait(driver, 15).until(
    EC.element_to_be_clickable(
        (By.XPATH, "//button[.//span[normalize-space()='OK']]")
    )
)

# Click the OK button
ok_button.click()


time.sleep(15)
# --- Wrap up ---
wait.until(EC.presence_of_all_elements_located)  # placeholder, keeps the session open briefly

driver.quit()
