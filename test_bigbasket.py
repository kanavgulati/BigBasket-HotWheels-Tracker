from playwright.sync_api import sync_playwright

PRODUCTS = {
    "Rapid Pulse": "https://www.bigbasket.com/pd/40372055/",
    "BMW 635 CSi": "https://www.bigbasket.com/pd/40367161/"
}

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(
        viewport={"width": 1440, "height": 1000}
    )

    for name, url in PRODUCTS.items():
        print(f"\n--- Testing {name} ---")

        response = page.goto(
            url,
            wait_until="domcontentloaded",
            timeout=60000
        )

        page.wait_for_timeout(5000)

        print("HTTP status:", response.status if response else None)
        print("URL:", page.url)
        print("Title:", page.title())
        print("Page content:")
        print(page.locator("body").inner_text()[:15000])

        page.screenshot(
            path=name.replace(" ", "_") + ".png"
        )

    browser.close()
