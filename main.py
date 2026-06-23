scores = [
    {"이름": "John", "국어": 90, "영어": 90, "수학": 100, "과학": 89},
    {"이름": "Peter", "국어": 80, "영어": 90, "수학": 100, "과학": 89},
    {"이름": "Susan", "국어": 90, "영어": 90, "수학": 100, "과학": 89},
    {"이름": "Sue", "국어": 80, "영어": 90, "수학": 100, "과학": 89},
]
def average(**item):
    print(item)
    exit()
    return (국어 + 영어 + 수학 + 과학)/4

if __name__ == '__main__':
    tmp = [
        {
            **item,
            "평균" : average(**item)
        } for item in scores if item["국어"] >= 90
    ]
    print(tmp)
    exit()

    tmp = []
    for item in scores:
        tmp.append({
            **item,
        })