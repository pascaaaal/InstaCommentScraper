"""
Scrape the comments of an Instagram post into comments.csv.

Based on https://github.com/AgiMaulana/instagram-comments-scraper (Selenium + login).
Instead of reading the page's HTML (whose class names change all the time), this
asks Instagram's comment API from inside the logged-in browser - the same JSON the
website itself loads when you scroll the comments.

Usage:
    uv run scraper.py https://www.instagram.com/p/DgXpTi-m4s4/ [max_pages]

The browser profile is kept in .chrome-profile/, so you only log in once.
"""
import csv
import json
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlencode, urlparse

from selenium import webdriver

PROFILE_DIR = Path(__file__).parent / ".chrome-profile"
OUTPUT = "comments.csv"
# Public app id the Instagram web client sends with every API call.
IG_APP_ID = "936619743392459"
ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_"


def shortcode_to_media_id(shortcode):
    """The shortcode in the post URL is the numeric media id written in base 64."""
    media_id = 0
    for char in shortcode:
        media_id = media_id * 64 + ALPHABET.index(char)
    return media_id


def open_browser():
    """Start Chrome with a persistent profile, so cookies (= the login) survive restarts."""
    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={PROFILE_DIR}")
    return webdriver.Chrome(options=options)


def ensure_logged_in(driver):
    """Wait for a manual login, unless the saved profile is still logged in."""
    driver.get("https://www.instagram.com/")
    if driver.get_cookie("sessionid"):
        print("Already logged in (saved session).")
        return
    print("Please log in in the browser window. Waiting...")
    while not driver.get_cookie("sessionid"):
        time.sleep(2)
    print("Logged in.")


def api_get(driver, path, params):
    """GET an Instagram API path from inside the page, so the browser's cookies are sent."""
    url = f"{path}?{urlencode(params)}"
    result = driver.execute_script(
        """
        const r = await fetch(arguments[0], {
            headers: {"X-IG-App-ID": arguments[1], "X-Requested-With": "XMLHttpRequest"}
        });
        return [r.status, await r.text()];
        """,
        url, IG_APP_ID,
    )
    status, body = result
    if status != 200:
        raise RuntimeError(f"Instagram answered {status} for {url}: {body[:300]}")
    return json.loads(body)


def to_row(c, reply_to=""):
    """One API comment -> one CSV row. reply_to = username of the parent comment."""
    return {
        "name": c["user"]["username"],
        "comment": " ".join(c["text"].split()),  # flatten line breaks
        "likes": c.get("comment_like_count", 0),
        "created_at": datetime.fromtimestamp(c["created_at"], timezone.utc).isoformat(),
        "reply_to": reply_to,
    }


def fetch_replies(driver, media_id, parent):
    """Page through the replies of one comment, in both directions of the thread."""
    rows, params = [], {}
    while True:
        data = api_get(driver, f"/api/v1/media/{media_id}/comments/{parent['pk']}/child_comments/", params)
        rows += [to_row(c, parent["user"]["username"]) for c in data.get("child_comments", [])]
        if data.get("has_more_tail_child_comments") and data.get("next_max_child_cursor"):
            params = {"max_id": data["next_max_child_cursor"]}
        elif data.get("has_more_head_child_comments") and data.get("next_min_child_cursor"):
            params = {"min_id": data["next_min_child_cursor"]}
        else:
            return rows
        time.sleep(1)


def fetch_comments(driver, media_id, max_pages):
    """Page through the top-level comments and fetch the replies of each."""
    rows, seen = [], set()
    params = {"can_support_threading": "true", "permalink_enabled": "false"}
    for page in range(1, max_pages + 1):
        data = api_get(driver, f"/api/v1/media/{media_id}/comments/", params)
        new = [c for c in data.get("comments", []) if c["pk"] not in seen]
        if not new:
            break  # at the end Instagram keeps sending a cursor, but only repeats comments
        for c in new:
            seen.add(c["pk"])
            rows.append(to_row(c))
            if c.get("child_comment_count"):
                rows += fetch_replies(driver, media_id, c)
        print(f"page {page}: {len(rows)} comments incl. replies so far")

        if not data.get("next_min_id"):
            break
        params["min_id"] = data["next_min_id"]
        time.sleep(2)  # be gentle, avoid rate limits
    return rows


def save_csv(rows, path):
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "comment", "likes", "created_at", "reply_to"])
        writer.writeheader()
        writer.writerows(rows)
    return len(rows)


def main():
    post_url = sys.argv[1]
    max_pages = int(sys.argv[2]) if len(sys.argv) > 2 else 100
    shortcode = urlparse(post_url).path.rstrip("/").split("/")[-1]

    driver = open_browser()
    try:
        ensure_logged_in(driver)
        driver.get(post_url)  # be on instagram.com so the API calls are same-origin
        rows = fetch_comments(driver, shortcode_to_media_id(shortcode), max_pages)
        print(f"Saved {save_csv(rows, OUTPUT)} comments to {OUTPUT}")
    finally:
        driver.quit()  # always close Chrome, otherwise the profile stays locked


if __name__ == "__main__":
    main()
