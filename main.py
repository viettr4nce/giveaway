from dotenv import load_dotenv
load_dotenv()

import time
import random
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

INSTAGRAM_USERNAME = os.getenv("IG_USERNAME")
INSTAGRAM_PASSWORD = os.getenv("IG_PASSWORD")


def login(driver, username, password):
    driver.get("https://www.instagram.com/accounts/login/")
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.NAME, "username"))
    )

    username_input = driver.find_element(By.NAME, "username")
    password_input = driver.find_element(By.NAME, "password")

    username_input.send_keys(username)
    password_input.send_keys(password)
    password_input.submit()

    # Wait for user to complete 2FA manually
    input("Please complete 2FA in the browser, then press Enter here to continue...")

    # Handle "Save Your Login Info?" popup
    try:
        not_now = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
        )
        not_now.click()
        time.sleep(2)
    except:
        pass

    # Handle "Turn on Notifications" popup
    try:
        not_now = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.XPATH, "//button[contains(text(),'Not Now')]"))
        )
        not_now.click()
        time.sleep(2)
    except:
        pass


def load_all_comments(driver, scroll_pause=30):
    """
    Scrolls inside the comments container until all comments are loaded.
    Works for posts where comments are inside a div with class 'x5yr21d.xw2csxc.x1odjw0f.x1n2onr6'.
    """
    print("Loading all comments...")

    try:
        # Wait for the comments container to appear
        comments_container = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.CSS_SELECTOR, "div.x5yr21d.xw2csxc.x1odjw0f.x1n2onr6"))
        )
    except:
        print("❌ Could not locate comments container.")
        return

    last_height = driver.execute_script("return arguments[0].scrollHeight", comments_container)

    while True:
        try:
            # Try clicking 'Load more comments' if it appears
            load_more_buttons = driver.find_elements(
                By.XPATH, "//button[contains(text(), 'Load more comments')]"
            )
            for btn in load_more_buttons:
                driver.execute_script("arguments[0].click();", btn)
                time.sleep(scroll_pause)

            # Scroll inside the comments container instead of the full window
            driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight;", comments_container)
            time.sleep(scroll_pause)

            new_height = driver.execute_script("return arguments[0].scrollHeight", comments_container)
            if new_height == last_height:
                print("✅ All comments fully loaded.")
                break
            last_height = new_height

        except Exception as e:
            print("⚠️ Scrolling stopped:", e)
            break


def get_comments(driver):
    """Extract usernames and comments from Instagram posts."""
    comments = []

    parent_blocks = driver.find_elements(
        By.CSS_SELECTOR,
        "div.html-div.xdj266r.x14z9mp.xat24cr.x1lziwak.xexx8yu.xyri2b.x18d9i69.x1c1uobl."
        "x9f619.xjbqb8w.x78zum5.x15mokao.x1ga7v0g.x16uus16.xbiv7yw.x1uhb9sk.x1plvlek."
        "xryxfnj.x1c4vz4f.x2lah0s.xdt5ytf.xqjyukv.x1qjc9v5.x1oa3qoh.x1nhvcw1"
    )

    # print(f"📝 Raw comment blocks detected: {len(parent_blocks)}")

    for block in parent_blocks:
        try:
            # Get the username from the first profile link (<a>)
            username = block.find_element(By.XPATH, ".//a[contains(@href, '/')]").text.strip()

            # Get the comment text from the second inner comment div (the biggest text area)
            comment_container = block.find_elements(
                By.CSS_SELECTOR,
                "div.html-div.xdj266r.x14z9mp.xat24cr.x1lziwak.xexx8yu.xyri2b.x18d9i69."
                "x1c1uobl.x9f619.xjbqb8w.x78zum5.x15mokao.x1ga7v0g.x16uus16.xbiv7yw."
                "x1uhb9sk.x1plvlek.xryxfnj.x1c4vz4f.x2lah0s"
            )

            if len(comment_container) < 2:
                continue

            # The second one is always the comment text block
            comment = comment_container[1].text.strip()

            if username and comment:
                comments.append((username, comment))

        except:
            continue

    # print(f"✅ Clean extracted comments: {len(comments)}")
    return comments


def draw_winners(comments, winners_count):
    """Pick winners one by one, randomly, with suspense and a final summary."""
    available = comments.copy()
    winners = []

    print("\n🎉 Picking winners...\n")
    for i in range(winners_count):
        print(f"Drawing winner #{i + 1}...")
        time.sleep(1.5)

        # Randomly select a winner
        winner = random.choice(available)
        available.remove(winner)
        winners.append(winner)

        user, comment = winner
        print(f"🏆 Winner #{i + 1}: @{user} — “{comment}”\n")
        time.sleep(1.5)

    # Final summary
    print("🎊 Final Winners 🎊")
    for idx, (user, comment) in enumerate(winners, start=1):
        print(f"{idx}. @{user}: {comment}")

    return winners


def main(url, winners_count):
    options = Options()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        login(driver, INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD)
        driver.get(url)
        time.sleep(5)

        load_all_comments(driver)
        comments = get_comments(driver)

        print(f"Total comments found: {len(comments)}")
        if not comments:
            print("❌ No comments found or comments are private/disabled.")
            return

        # Pick winners live-style
        if len(comments) < winners_count:
            print("⚠️ Not enough comments to pick that many winners.")
            winners_count = len(comments)

        # New loop to keep drawing winners or exit
        while True:
            winners = draw_winners(comments, winners_count)

            choice = input("\nPress Enter to draw again, or type 'q' to quit: ").strip().lower()
            if choice == "q":
                print("👋 Exiting and closing browser.")
                break  # Exit the loop and quit the browser
            else:
                print("\n🔁 Redrawing winners...\n")  # Continue to redraw

    finally:
        driver.quit()


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Instagram Giveaway Comment Scraper")
    parser.add_argument("--url", required=True, help="Instagram post URL")
    parser.add_argument("--winners", type=int, default=1, help="Number of winners to pick")
    args = parser.parse_args()

    main(args.url, args.winners)

# RUN CODE
# python main.py --url "{instagram_url}" --winners {num_of_winners}