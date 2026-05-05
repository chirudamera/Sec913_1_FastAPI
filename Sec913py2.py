# json file explanation
products =[
    {"name":"Laptop", "price": 78000},
    {"name":"Mobile", "price": 25000},
    {"name":"Tablet", "price": 15000},
    {"name":"Headphones", "price": 5000},
]

#define range of price
min_price = int(input("Enter minimum price: "))
max_price = int(input("Enter maximum price: "))

#filtered products
filtered = [p for p in products if min_price <= p["price"] <= max_price]

#sort by price
sorted_products = sorted(filtered, key=lambda x: x["price"])

#display result
for p in sorted_products:
    print(f"{p['name']}: {p['price']}")