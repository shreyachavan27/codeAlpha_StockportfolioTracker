stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 150
}

num_stocks = int(input("How many stocks do you want to enter? "))

total_investment = 0
portfolio = []

for i in range(num_stocks):

    stock_name = input("Enter stock name: ").upper()

    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:

        price = stock_prices[stock_name]

        investment = price * quantity

        total_investment += investment

        portfolio.append(
            f"{stock_name} - Quantity: {quantity}, Investment: {investment}"
        )

        print("Investment:", investment)

    else:
        print("Stock not available!")

print("\nTotal Investment:", total_investment)

with open("portfolio.txt", "w") as file:

    file.write("STOCK PORTFOLIO REPORT\n")

    for item in portfolio:
        file.write(item + "\n")

    file.write(f"\nTotal Investment: {total_investment}")

print("Portfolio saved successfully!")