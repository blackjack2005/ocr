def is_multiple_of_5(s):
    try:
        return float(s) % 5 == 0
    except ValueError:
        return False

with open("total.csv", "r", encoding="utf-8") as f:
    for line in f:
        score = line.split(",")[1]
        if not is_multiple_of_5(score):
            print(score)
            