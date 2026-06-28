from playwright.sync_api import sync_playwright
import os
import subprocess

def run():
    search_keyword = "Playwright"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        page.goto("https://www.hyland.com")

        # Click Careers
        page.get_by_role("link", name="careers", exact=False).click()

        # Open new page (Join our team)
        with context.expect_page() as new_page:
            page.get_by_role("link", name="join our team", exact=False).first.click()
        career_page = new_page.value

        career_page.wait_for_load_state("domcontentloaded")

        # Switch to iframe
        frame = career_page.frame_locator('iframe[name="icims_content_iframe"]')

        search_box = frame.get_by_role("textbox", name="Start your job search here")
        search_box.wait_for(state="visible", timeout=20000)

        search_box.fill("")
        search_box.fill(search_keyword)
        search_box.press("Enter")

        career_page.wait_for_timeout(7000)

        job_cards = frame.locator("ul.iCIMS_JobsTable li.iCIMS_JobCardItem")
        job_count = job_cards.count()

        print(f"Search Keyword: {search_keyword}")
        print(f"Total job cards found: {job_count}")

        job_ids = []

        for i in range(job_count):
            job_card = job_cards.nth(i)

            job_id_locator = job_card.locator(
                "xpath=.//dt[normalize-space(.)='Job ID']/following-sibling::dd[contains(@class,'iCIMS_JobHeaderData')][1]//span"
            )

            if job_id_locator.count() > 0:
                job_id = job_id_locator.text_content()
                if job_id and job_id.strip():
                    job_ids.append(job_id.strip())

        unique_job_ids = list(set(job_ids))

        print("Extracted Job IDs:")
        print(unique_job_ids)

        # Prepare file content
        if len(unique_job_ids) > 0:
            file_content = (
                f"Hyland Job Search Results\n"
                f"Search Keyword: {search_keyword}\n"
                f"Total Job Cards Found: {job_count}\n"
                f"Total Unique Job IDs Found: {len(unique_job_ids)}\n\n"
                f"Job IDs:\n" +
                "\n".join(unique_job_ids)
            )
        else:
            file_content = (
                f"Hyland Job Search Results\n"
                f"Search Keyword: {search_keyword}\n"
                f"Total Job Cards Found: {job_count}\n"
                f"Total Unique Job IDs Found: 0\n\n"
                f"No Job IDs found for keyword: {search_keyword}"
            )

        file_path = os.path.join(os.getcwd(), f"Hyland {search_keyword} Job Cards.txt")

        # Write to file
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(file_content)

        print(f"Job IDs saved successfully at: {file_path}")

        # Open in Notepad (Windows)
        subprocess.run(["notepad", file_path])

        browser.close()


run()