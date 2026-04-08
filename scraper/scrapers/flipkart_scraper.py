from playwright.sync_api import sync_playwright
import urllib.parse


# def search_flipkart(query: str):
#     products = []

#     encoded_query = urllib.parse.quote(query)
#     url = f"https://www.flipkart.com/search?q={encoded_query}"

#     with sync_playwright() as p:
#         browser = p.chromium.launch(headless=False)
#         context = browser.new_context(
#             user_agent="Mozilla/5.0"
#         )
#         page = context.new_page()

#         page.goto(url, timeout=60000)

#         # HANDLE LOGIN POPUP
#         try:
#             page.wait_for_selector("button._2KpZ6l._2doB4z", timeout=3000)
#             page.click("button._2KpZ6l._2doB4z")
#             print("Popup closed")
#         except:
#             pass

#         page.wait_for_timeout(2000)

#         items = page.query_selector_all("div.jIjQ8S")

#         print("Items found:", len(items))

#         for item in items:
#             try:
#                 title_el = item.query_selector("div._4rR01T")
#                 price_el = item.query_selector("div._30jeq3._1_WHN1")
#                 link_el = item.query_selector("a")
#                 image_el = item.query_selector("img")

#                 if not title_el:
#                     continue

#                 title = title_el.inner_text()

#                 price = price_el.inner_text() if price_el else None
#                 if price:
#                     price = price.replace("₹", "").replace(",", "")

#                 link = link_el.get_attribute("href") if link_el else None
#                 full_link = "https://www.flipkart.com" + link if link else None

#                 image = image_el.get_attribute("src") if image_el else None

#                 products.append({
#                     "title": title,
#                     "price": price,
#                     "image": image,
#                     "url": full_link,
#                     "source": "flipkart"
#                 })

#             except Exception as e:
#                 print("Error:", e)
#                 continue

#         browser.close()

#     return products


def search_flipkart(query: str):
    from playwright.sync_api import sync_playwright
    import urllib.parse

    products = []

    encoded_query = urllib.parse.quote(query)
    url = f"https://www.flipkart.com/search?q={encoded_query}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        )
        page = context.new_page()

        page.goto(url, timeout=60000)
        page.wait_for_timeout(2000)

        items = page.query_selector_all("div.jIjQ8S")
        print("Items found:", len(items))

        for item in items[:10]:
            try:
                link_el = item.query_selector("a.k7wcnx")
                title_el = item.query_selector("div.RG5Slk")
                price_el = item.query_selector("div.hZ3P6w")
                image_el = item.query_selector("img.UCc1lI")

                link = link_el.get_attribute("href") if link_el else None
                full_link = "https://www.flipkart.com" + link if link else None

                title = title_el.inner_text() if title_el else None

                price = price_el.inner_text() if price_el else None
                if price:
                    price = int(price.replace("₹", "").replace(",", ""))

                image = image_el.get_attribute("src") if image_el else None

                # print("DEBUG:", title, full_link)

                if title and full_link:
                    products.append({
                        "title": title,
                        "price": price,
                        "image": image,
                        "url": full_link,
                        "source": "flipkart"
                    })

            except Exception as e:
                print("Error:", e)
                continue

        browser.close()

    return products