from playwright.sync_api import sync_playwright
import urllib.parse


def search_amazon(query: str):
    products = []

    encoded_query = urllib.parse.quote(query)
    url = f"https://www.amazon.in/s?k={encoded_query}"

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
        )
        page = context.new_page()

        page.goto(url, timeout=60000)

        # wait specifically for product items
        page.wait_for_selector("div[data-component-type='s-search-result']", timeout=10000)
        # Let page fully load
        page.wait_for_timeout(2000)

        # # Scroll to trigger lazy loading
        # page.mouse.wheel(0, 2000)

        # Wait again after scroll
        # page.wait_for_timeout(2000)

        items = page.query_selector_all("div[data-component-type='s-search-result']")
        print("Items found:", len(items))

        # print(page.content()[:1000])

        for item in items[:10]:
            try:
                title_el = item.query_selector("h2 span")
                link_el = item.query_selector("a.a-link-normal")
                image_el = item.query_selector("img")

                title = title_el.inner_text().strip() if title_el else None

                link = link_el.get_attribute("href") if link_el else None
                full_link = "https://www.amazon.in" + link if link else None
                
                # Remove sponsored ads
                if "sspa" in full_link:
                    continue

                image = image_el.get_attribute("src") if image_el else None

                price_whole = item.query_selector(".a-price-whole")
                price_fraction = item.query_selector(".a-price-fraction")

                if price_whole:
                    price = price_whole.inner_text()
                    if price_fraction:
                        price += "." + price_fraction.inner_text()
                else:
                    price = None
                
                if price:
                    price = int(price.replace(",", ""))
                
                # print("DEBUG:", title, full_link)

                if title and full_link:
                    products.append({
                        "title": title,
                        "price": price,
                        "image": image,
                        "url": full_link,
                        "source": "amazon"
                    })
                if not title or not full_link:
                    continue

            except Exception as e:
                print("Error:", e)
                continue

        # for item in items[:10]:
        #     try:
        #         title_el = item.query_selector("h2")
        #         link_el = item.query_selector("h2 a")
        #         image_el = item.query_selector("img")

        #         if not title_el or not link_el:
        #             continue

        #         title = title_el.inner_text().strip()

        #         link = link_el.get_attribute("href")
        #         full_link = "https://www.amazon.in" + link if link else None

        #         image = image_el.get_attribute("src") if image_el else None

        #         price_whole = item.query_selector(".a-price-whole")
        #         price_fraction = item.query_selector(".a-price-fraction")

        #         if price_whole:
        #             price = price_whole.inner_text()
        #             if price_fraction:
        #                 price += "." + price_fraction.inner_text()
        #         else:
        #             price = None

        #         products.append({
        #             "title": title,
        #             "price": price,
        #             "image": image,
        #             "url": full_link,
        #             "source": "amazon"
        #         })

        #     except Exception as e:
        #         print("Error:", e)
        #         continue
        #     browser.close()
    
    return products

def get_amazon_product(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(
            user_agent="Mozilla/5.0"
        )
        page = context.new_page()

        page.goto(url, timeout=60000)

        page.wait_for_selector("#productTitle")

        title = page.query_selector("#productTitle").inner_text().strip()

        price_whole = page.query_selector(".a-price-whole")
        price_fraction = page.query_selector(".a-price-fraction")

        if price_whole:
            price = price_whole.inner_text()
            if price_fraction:
                price += "." + price_fraction.inner_text()
        else:
            price = None

        image = page.query_selector("#landingImage").get_attribute("src")

        browser.close()

        return {
            "title": title,
            "price": price,
            "image": image,
            "url": url,
            "source": "amazon"
        }