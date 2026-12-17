# tezbozor-lambda

Morning product analytics module for the **TezBozor** online grocery shop. It analyzes warehouse products (prices, ratings, stock levels, categories, discounts, and total inventory value) using clean Python functional programming tools and `lambda` expressions without `for` or `while` loops.

## Author
- **Full Name:** Odilova E'zozxon
- **Group:** 101-Group

## Project Structure
```text
tezbozor-lambda/
├── data.py          # Ready-made product data
├── analytics.py     # 10 analytics tasks using lambda functions
├── main.py          # Prints the morning report
├── README.md        # Project description and output
└── .gitignore       # Ignores __pycache__/ and .idea/
   ```
## Requirements

- Python 3.8 or newer
- No external packages are required; the project uses Python's built-in functions.

## How to run

1. Open a terminal in the project folder.
2. Run:

   ```
   python main.py


   On some systems, use `python3 main.py` instead.

## Python topics used

- **Lambda functions:** small anonymous functions used as conditions and sorting keys.
- **`sorted()`:** sorts products by price, rating, category, and price.
- **`filter()`:** selects products that are in stock, belong to a category, or have low stock.
- **`map()`:** extracts product names and calculates discounted prices and stock values.
- **`max()` and `min()`:** find the most expensive and cheapest products.
- **`sum()`:** adds the value of all units held in the warehouse.

The analytics functions return new lists or values and do not modify the original `products` data. The analytics module contains no `for` or `while` loops.

## Program output

```text
=== TezBozor report ===
1. By price: ['Bread', 'Milk', 'Sugar', 'Apple', 'Juice', 'Banana', 'Rice', 'Tea', 'Cheese', 'Honey']
2. Top 3 rated: ['Bread', 'Honey', 'Cheese']
3. In stock: ['Apple', 'Bread', 'Rice', 'Milk', 'Cheese', 'Tea', 'Honey', 'Juice']
4. Drinks: ['Tea', 'Juice']
5. 10% discount: [('Milk', 12600), ('Cheese', 85500)]
6. Most expensive: Honey | Cheapest: Bread
7. Stock value: 5931000 UZS
8. Labels: [('Apple', 'cheap'), ('Banana', 'cheap'), ('Bread', 'cheap'), ('Rice', 'expensive')]
9. Low stock: ['Cheese', 'Honey', 'Juice']
10. Category, then price: ['Bread', 'Milk', 'Cheese', 'Juice', 'Tea', 'Apple', 'Banana', 'Sugar', 'Rice', 'Honey']
```

## Analytics functions

| Function | Purpose |
|---|---|
| `sort_by_price(products)` | Sorts products from cheapest to most expensive. |
| `top_rated(products, n=3)` | Returns the `n` products with the highest ratings. |
| `in_stock(products)` | Returns products with stock greater than zero. |
| `by_category(products, category)` | Selects products from one category. |
| `names(products)` | Returns only the product names. |
| `discounted(products, percent)` | Returns `(name, discounted_price)` pairs. |
| `most_expensive(products)` | Returns the product with the highest price. |
| `cheapest(products)` | Returns the product with the lowest price. |
| `stock_value(products)` | Calculates the total value of the warehouse stock (`price × stock`). |
| `price_label(price)` | Labels a price below 30,000 UZS as `cheap`; otherwise `expensive`. |
| `low_stock(products, limit=10)` | Selects products with stock above zero and below the limit. |
| `sort_by_category_then_price(products)` | Sorts first by category and then by price. |

## GitHub submission

Create a **public** GitHub repository named `tezbozor-lambda`, then connect this project folder to it and push the commits. The repository must contain these five project files. The assignment requires at least five meaningful commits; commit messages should describe the work completed rather than using messages such as `update` or `fix`.

