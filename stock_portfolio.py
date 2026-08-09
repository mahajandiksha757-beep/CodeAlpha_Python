stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGLE": 140,
    "MSFT": 330
}

total = 0

while True:
    stock = input("Enter Stock Name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        qty = int(input("Enter Quantity: "))
        total += stocks[stock] * qty
    else:
        print("Stock not found!")

print("\nTotal Investment Value =", total)

choice = input("Save result to file? (yes/no): ").lower()

if choice == "yes":
    with open("investment.txt", "w") as file:
        file.write(f"Total Investment Value = {total}")
    print("Saved Successfully!")