import pandas as pd
{
    'A': {'총판매액': 5000, '총수익': 1200, '총수량': 30},
    'B': {'총판매액': 3000, '총수익': 800, '총수량': 15},
    'C': {'총판매액': 7000, '총수익': 2000, '총수량': 50},
    'D': {'총판매액': 1000, '총수익': 300, '총수량': 10},
}

def get_product_summary(sales, unique_products):
    summary = {}
    for product in unique_products:
        summary[product] = {"총판매액": 0, "총수익": 0, "총수량": 0}

    for sale in sales:
        product = sale["제품명"]
        summary[product]["총판매액"] += sale["판매액"]
        summary[product]["총수익"] += sale["수익"]
        summary[product]["총수량"] += sale["수량"]

    return summary




if __name__ == "__main__":
    sales = pd.read_csv("./data/new_sales.csv").to_dict("records")

    unique_products = []
    for sale in sales:
        unique_products.append(sale["제품명"])
    unique_products = list(set(unique_products))
    print(unique_products)