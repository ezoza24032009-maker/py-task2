def sort_by_price(products):
    return sorted(products, key=lambda p: p["price"])


def top_rated(products, n=3):
    return sorted(products, key=lambda p: p["rating"], reverse=True)[:n]


def in_stock(products):
    return list(filter(lambda p: p["stock"] > 0, products))


def by_category(products, category):
    return list(filter(lambda p: p["category"] == category, products))


def names(products):
    return list(map(lambda p: p["name"], products))


def discounted(products, percent):
    return list(map(lambda p: (p["name"], p["price"] * (100 - percent) // 100), products))


def most_expensive(products):
    return max(products, key=lambda p: p["price"])


def cheapest(products):
    return min(products, key=lambda p: p["price"])


def stock_value(products):
    return sum(map(lambda p: p["price"] * p["stock"], products))


price_label = lambda price: "cheap" if price < 30000 else "expensive"


def low_stock(products, limit=10):
    return list(filter(lambda p: 0 < p["stock"] < limit, products))


def sort_by_category_then_price(products):
    return sorted(products, key=lambda p: (p["category"], p["price"]))