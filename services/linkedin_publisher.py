from playwright.sync_api import sync_playwright
import os
import time


class LinkedInPublisher:

    def publish(self, post_text, media_files, media_type):

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=False)

            context = browser.new_context(
                storage_state="linkedin_session.json"
            )

            page = context.new_page()

            page.goto("https://www.linkedin.com/feed/")

            time.sleep(5)

            # Start post
            page.get_by_role("button", name="Start a post").click()

            time.sleep(3)

            # Write text
            page.locator("div.ql-editor").click()
            page.locator("div.ql-editor").press_sequentially(post_text)

            time.sleep(2)

            if media_type == "single_image":

                file_path = os.path.abspath(media_files[0])

                page.locator("//button[@aria-label='Add media']/span//*[local-name()='svg']").click()

                time.sleep(2)

                page.locator("input[type='file']").set_input_files(file_path)

                time.sleep(5)

                page.get_by_role("button", name="Next").click()


            elif media_type == "pdf_carousel":

                file_path = os.path.abspath(media_files[0])
                page.locator("//button[@aria-label='More']/span//*[local-name()='svg']").click()
                time.sleep(2)
                page.locator("//button[@aria-label='Add a document']/span//*[local-name()='svg']").click()
                time.sleep(2)
                page.locator("input[type='file']").set_input_files(file_path)
                time.sleep(5)

                # LinkedIn requires next step for PDFs
                page.locator("//div[contains(@class,'document-title-form')]/input").fill(post_text[:20])
                time.sleep(3)
                page.get_by_role("button", name="Done").click()

                time.sleep(3)


            # Publish
            page.locator("//div[@class='share-box_actions']/button/span[text()='Post']").click()

            print("Post published successfully")

            time.sleep(5)

            browser.close()