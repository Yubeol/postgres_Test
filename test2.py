import pandas as pd

def sales_amount(**sale):
    return sale['수량'] * (sale["단가"] * (1 - sale['할인율']))

def sales_profit(**sale):
    return sale['수량'] * (sale["단가"]*(1-sale['할인율']) - sale["원가"])

if __name__ == '__main__':
    sales = pd.read_csv('./data/sales.csv').to_dict('records')
    new_sales = [
        {
            **sale,
            "판매금액": sales_amount(**sale),
            "순이익": sales_profit(**sale)
        } for sale in sales
    ]

    summary = {}
    for sale in new_sales:
        product = sale["제품명"]
        if product not in summary.keys():
            summary[product] = {
                "총판매액": 0,
                "총순이익": 0,
                "총수량": 0
            }
        summary[product]["총판매액"] = int(summary[product]["총판매액"] + sale["판매금액"])
        summary[product]["총순이익"] = int(summary[product]["총순이익"] + sale["순이익"])
        summary[product]["총수량"] = int(summary[product]["총수량"] + sale["수량"])

    print(summary)
    exit()

