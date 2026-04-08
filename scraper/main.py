from fastapi import FastAPI

app = FastAPI()

# @app.get("/")
# def root():
#     return {"message": "Scraper running 🚀"}

from fastapi import FastAPI
from scrapers.amazon_scraper import search_amazon, get_amazon_product
from scrapers.flipkart_scraper import search_flipkart
import concurrent.futures

app = FastAPI()


# @app.get("/search")
# def search(q: str):
#     return search_amazon(q)


# @app.get("/product")
# def product(url: str):
#     return get_amazon_product(url)

# @app.get("/flipkart")
# def flipkart(q: str):
#     return search_flipkart(q)


# @app.get("/search-all")
# def search_all(q: str):
#     amazon_results = search_amazon(q)
#     flipkart_results = search_flipkart(q)

#     combined = amazon_results + flipkart_results
#     combined = sorted(combined, key=lambda x: x["price"] or 0)
#     return combined

@app.get("/search-all")
def search_all(q: str):

    # threads might interfere with multiple requests later on:
    
    # with concurrent.futures.ThreadPoolExecutor() as executor:
    #     amazon_future = executor.submit(search_amazon, q)
    #     flipkart_future = executor.submit(search_flipkart, q)

    #     amazon_results = amazon_future.result()
    #     flipkart_results = flipkart_future.result()

    
    amazon_results = search_amazon(q)
    flipkart_results = search_flipkart(q)

    combined = amazon_results + flipkart_results

    # STEP 1: Filter irrelevant
    def is_relevant(product, query):
        return query.lower() in product["title"].lower()

    combined = [p for p in combined if is_relevant(p, q)]

   
    # STEP 2: Remove bad titles
    combined = [p for p in combined if len(p["title"].split()) > 2]


    # STEP 3: Sort
    combined = sorted(combined, key=lambda x: x["price"] or 0)

    return combined[:25]