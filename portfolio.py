import csv

# Step 1: Read stock prices from CSV
stock_prices = {}

with open("stock_prices.csv", "r") as file:
    reader = csv.DictReader(file)

    for row in reader:
        ticker = row["Ticker"].upper()
        price = float(row["Current_Price"])
        stock_prices[ticker] = price

print("Stock prices loaded successfully!")

# Step 2: Get portfolio details
portfolio = {}

n = int(input("Enter number of stocks: "))

for i in range(n):

    ticker = input("Enter stock ticker: ").upper()

    if ticker not in stock_prices:
        print("Stock not found in CSV. Try again.")
        continue

    buy_price = float(input("Enter buy price: "))
    quantity = int(input("Enter quantity: "))

    portfolio[ticker] = {
        "buy_price": buy_price,
        "quantity": quantity
    }

# Step 3: Calculate portfolio performance
total_investment = 0
total_current_value = 0

print("\n----- PORTFOLIO SUMMARY -----")

for ticker, details in portfolio.items():

    buy_price = details["buy_price"]
    quantity = details["quantity"]
    current_price = stock_prices[ticker]

    invested = buy_price * quantity
    current_value = current_price * quantity

    profit_loss = current_value - invested
    percentage = (profit_loss / invested) * 100

    total_investment += invested
    total_current_value += current_value

    print("\nStock:", ticker)
    print("Invested Amount:", invested)
    print("Current Value:", current_value)
    print("Profit/Loss:", profit_loss)
    print("Gain/Loss Percentage:", round(percentage, 2), "%")

# Step 4: Display total portfolio value
total_profit_loss = total_current_value - total_investment

print("\n----- TOTAL PORTFOLIO -----")
print("Total Investment:", total_investment)
print("Total Current Value:", total_current_value)
print("Total Profit/Loss:", total_profit_loss)

if total_investment > 0:
    total_percentage = (total_profit_loss / total_investment) * 100
    print("Overall Gain/Loss:", round(total_percentage, 2), "%")
    # Step 5: Save portfolio summary to CSV
    # Step 5: Save portfolio summary to CSV

with open("portfolio_summary.csv", "w", newline="") as file:

    fieldnames = [
        "Ticker",
        "Buy Price",
        "Current Price",
        "Quantity",
        "Investment",
        "Current Value",
        "Profit/Loss",
        "Percentage"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()

    for ticker, details in portfolio.items():

        buy_price = details["buy_price"]
        quantity = details["quantity"]
        current_price = stock_prices[ticker]

        invested = buy_price * quantity
        current_value = current_price * quantity
        profit_loss = current_value - invested
        percentage = (profit_loss / invested) * 100

        writer.writerow({
            "Ticker": ticker,
            "Buy Price": buy_price,
            "Current Price": current_price,
            "Quantity": quantity,
            "Investment": invested,
            "Current Value": current_value,
            "Profit/Loss": profit_loss,
            "Percentage": round(percentage, 2)
        })

print("\nPortfolio report saved successfully!")
print("File Name: portfolio_summary.csv")