import getpass
from playwright.sync_api import sync_playwright


def fill_day_entries(page, entries):
    existing_blocks = page.locator("input[id^='TimeIn']").count()

    while existing_blocks < len(entries):
        page.get_by_role("link", name="Add").click()
        existing_blocks += 1
        page.wait_for_selector(f"#TimeIn{existing_blocks}")

    for i, (in_time, in_ampm, out_time, out_ampm) in enumerate(entries, start=1):
        page.fill(f"#TimeIn{i}", in_time)
        page.select_option(f"#TimeInAMPM{i}", in_ampm)

        page.fill(f"#TimeOut{i}", out_time)
        page.select_option(f"#TimeOutAMPM{i}", out_ampm)

        page.keyboard.press("Tab")
        page.wait_for_timeout(100)

def save_and_close(page):
    page.keyboard.press("Tab")
    page.wait_for_timeout(100)

    page.locator("text=Save & Exit").last.click()
    page.wait_for_selector("#TimeIn1", state="detached")


with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://timesheet.ucr.edu/")
    username = input("Enter username: ")
    password = getpass.getpass("Enter password: ")

    page.get_by_label("UCR NetID").fill(username)
    page.get_by_label("Password").fill(password)

    page.get_by_role("button", name="Sign In").click()

    print("Approve Duo on your phone...")
    page.get_by_role("button", name="No, other people use this device").click()

    page.wait_for_url("**timesheet.ucr.edu**")
    print("Login complete!")

    page.get_by_role("link", name="Edit/Complete Current Timesheet").click()
    page.locator("text= - ").first.click()

    page.wait_for_selector("td:has-text('Click to add hours')")

    schedule = {
        "MONDAY": [
            ("09:00", "am", "10:00", "am"),
            ("12:00", "pm", "01:00", "pm"),
        ],
        "WEDNESDAY": [
            ("09:00", "am", "11:00", "am"),
            ("01:00", "pm", "03:00", "pm"),
        ],
        "THURSDAY": [
            ("09:00", "am", "11:00", "am"),
        ],
    }

    for day, entries in schedule.items():
        print(f"\nLogging all {day}s in this biweekly sheet...")

        rows = page.locator(f"tr:has-text('{day}')")

        count = rows.count()

        for i in range(count):
            print(f"  -> {day} occurrence {i+1}")

            rows.nth(i).locator("text=Click to add hours").first.click()
            page.wait_for_selector("#TimeIn1")

            fill_day_entries(page, entries)
            save_and_close(page)

            page.wait_for_selector("td:has-text('Click to add hours')")

    print("\nAll days logged successfully for both weeks.")

    save_button = page.get_by_role("link", name="Save")
    save_button.click()

    page.wait_for_timeout(100)

    main_menu = page.get_by_role("link", name="Main Menu")
    main_menu.wait_for(state="visible")
    main_menu.click()

    page.wait_for_load_state("networkidle")

    print("Saved and returned to Main Menu.")

    input("Press ENTER to close...")