import csv
import random

PRODUCTS = {
    "Laptop": ("Electronics", 1000.00),
    "Smartphone": ("Electronics", 800.00),
    "Monitor": ("Electronics", 250.00),
    "Headphones": ("Electronics", 90.00),
    "USB Cable": ("Accessories", 5.00),
    "Mouse": ("Accessories", 25.00),
    "Office Chair": ("Furniture", 110.00),
    "Desk": ("Furniture", 180.00),
}

STATUSES = ["completed", "cancelled", "pending"]

def generate_sales_csv(path, count = 150):
    with open(path, "w", newline="", encoding="utf-8") as csvfile :
        csvwriter = csv.writer(csvfile)
        csvwriter.writerow(["id", "product", "category", "quantity", "price", "status"])
        for i in range (1, count+1):
            product = random.choice(list(PRODUCTS))
            category, price = PRODUCTS[product]
            quantity = random.randint(1, 5)
            status = random.choice(STATUSES)
            if i % 40 == 0:
                quantity = -1
            if i % 55 == 0:
                status = "unknown"
            csvwriter.writerow([i, product, category, quantity, f"{price:.2f}", status])

def read_sales(path, chunk_size=20):
    with open(path, "r", newline="" , encoding="utf-8") as csvfile :
        csvreader = csv.DictReader(csvfile)
        chunk = []
        for row in csvreader:
            chunk.append(row)
            if len(chunk) == chunk_size:
                yield chunk
                chunk = []

        if chunk:
            yield chunk

if __name__ == "__main__":
    generate_sales_csv("data/sales.csv")
    print("data/sales.csv создан")