from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    
    browser = p.chromium.launch(headless=False)
    
    context = browser.new_context()
    
    page = context.new_page()
    print("Launching Browser")
    # Navigate
    page.goto("https://www.w3schools.com/html/html_forms.asp")
    
    # Wait for load
    page.wait_for_load_state("domcontentloaded")
    print("DOM Content Loaded")
    
    # Fill form
    page.fill('input[name="fname"]', "Arokia")
    page.fill('input[name="lname"]', "Martin")
    print("Details Entered Successfully")

    # Click submit
    page.click('input[type="submit"]')
    print("Submitting")
    # Wait
    page.wait_for_timeout(10000)
    print("Execution Successfull")
    
    # browser.close()  # optional