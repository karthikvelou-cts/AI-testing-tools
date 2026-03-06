"""
Test Case: Login with valid email and password.
Steps:
1. Open login page
2. Enter email
3. Enter password
4. Click login button
5. Verify dashboard loads
"""

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException


def test_login_with_valid_credentials():
    # Test data (replace with real application values)
    login_url = "https://brainyquizy.vercel.app/auth"
    email_value = "rithik@gmail.com"
    password_value = "xxxxxxxxxxxxx"

    # Start Chrome browser session
    driver = webdriver.Chrome()
    driver.maximize_window()

    try:
        wait = WebDriverWait(driver, 10)

        # Step 1: Open login page
        driver.get(login_url)

        # Step 2: Enter email
        # App uses placeholder/type-based inputs (no id attributes for these fields)
        email_input = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input[type='email']"))
        )
        email_input.clear()
        email_input.send_keys(email_value)

        # Step 3: Enter password
        password_input = wait.until(
            EC.visibility_of_element_located((By.CSS_SELECTOR, "input[placeholder='Password']"))
        )
        password_input.clear()
        password_input.send_keys(password_value)

        # Step 4: Click login button
        # The page has two "Login" buttons (tab + submit). Click the form submit button.
        login_button = wait.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, "form button.btn-primary"))
        )
        login_button.click()

        # Step 5: Verify dashboard loads
        # Wait for either success redirect or a visible error message on the auth page
        result_wait = WebDriverWait(driver, 20)
        try:
            result_wait.until(
                lambda d: "/dashboard" in d.current_url
                or len(
                    d.find_elements(
                        By.XPATH,
                        "//p[contains(@class,'text-rose-700') and normalize-space()]",
                    )
                )
                > 0
            )
        except TimeoutException:
            raise AssertionError(
                f"Login result not visible within timeout. Current URL: {driver.current_url}"
            )

        if "/dashboard" in driver.current_url:
            dashboard_text = wait.until(
                EC.visibility_of_element_located(
                    (By.XPATH, "//*[contains(normalize-space(), 'Dashboard')]")
                )
            )
            assert dashboard_text.is_displayed(), "Dashboard did not load successfully."
            print("Test Passed: Login successful and dashboard loaded.")
        else:
            errors = driver.find_elements(
                By.XPATH, "//p[contains(@class,'text-rose-700') and normalize-space()]"
            )
            error_text = errors[0].text if errors else "Unknown login failure."
            raise AssertionError(
                f"Login failed. URL stayed at: {driver.current_url}. Error: {error_text}"
            )
    finally:
        # Close browser session
        driver.quit()


if __name__ == "__main__":
    test_login_with_valid_credentials()
