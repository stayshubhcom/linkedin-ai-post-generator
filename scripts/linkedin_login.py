from playwright.sync_api import sync_playwright


def login():

    with sync_playwright() as p:

        browser = p.chromium.launch(headless=False)

        context = browser.new_context()

        page = context.new_page()

        page.goto("https://www.linkedin.com/login")

        print("\nLogin manually in the browser...")
        print("After login press ENTER here.\n")

        input()

        context.storage_state(path="linkedin_session.json")

        print("Session saved successfully")

        browser.close()


if __name__ == "__main__":
    login()