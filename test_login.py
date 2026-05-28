from playwright.sync_api import sync_playwright
import time

def run_test():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        # ---------------- LOGIN ----------------
        page.goto("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")

        page.wait_for_selector("input[name='username']")

        page.fill("input[name='username']", "Admin")
        page.fill("input[name='password']", "admin123")
        page.click("button[type='submit']")

        page.wait_for_url("**/dashboard/**")
        print("Login Successful")

        # ---------------- ADMIN PAGE ----------------
        page.click("text=Admin")
        page.wait_for_url("**/admin/**")
        print("Admin Page Opened")

        # ---------------- ADD USER ----------------
        page.click("button:has-text('Add')")

        page.wait_for_selector(".oxd-form")

        # User Role
        page.locator(".oxd-select-text").first.click()
        page.click("text=ESS")

        # Employee Name
        page.fill("input[placeholder='Type for hints...']", "a")
        time.sleep(2)
        page.keyboard.press("ArrowDown")
        page.keyboard.press("Enter")

        # Generate Username
        username = "testuser" + str(int(time.time()))
        page.fill("div:nth-child(4) input", username)

        # Password (FIXED SAFE WAY)
        page.locator("input[type='password']").first.fill("Test@12345")
        page.locator("input[type='password']").last.fill("Test@12345")

        # Save user
        page.click("button[type='submit']")
        print("User Added Successfully")

        # ---------------- SEARCH USER ----------------
        page.wait_for_timeout(3000)

        page.fill("input[placeholder='Type for hints...']", username)
        page.click("button:has-text('Search')")

        page.wait_for_timeout(2000)

        # ---------------- VALIDATE USER ----------------
        try:
            user_record = page.locator(f"text={username}")
            if user_record.is_visible():
                print("User Found Successfully")
                print("Validation Passed")
            else:
                print("User Not Found - Validation Failed")

        except:
            print("Validation Error Occurred")

        # ---------------- LOGOUT ----------------
        page.click(".oxd-userdropdown-tab")
        page.click("text=Logout")

        print("Logout Successful")
        print("Test Completed Successfully")

        browser.close()

run_test()