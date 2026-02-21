# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 370,
    "AMZN": 175
}

portfolio = {}
total_value = 0

print("=== Stock Portfolio Tracker ===")
print(f"Available stocks: {', '.join(stock_prices.keys())}")
print("Enter stock symbol and quantity (or 'done' to finish)\n")

# Input stock holdings
while True:
    symbol = input("Stock symbol (or 'done'): ").upper()
    
    if symbol == "DONE":
        break
    
    if symbol not in stock_prices:
        print(f"Stock '{symbol}' not found. Available: {', '.join(stock_prices.keys())}")
        continue
    
    try:
        quantity = int(input(f"Quantity of {symbol}: "))
        if quantity <= 0:
            print("Quantity must be positive.")
            continue
        
        portfolio[symbol] = quantity
        print(f"Added {quantity} shares of {symbol}\n")
    except ValueError:
        print("Please enter a valid number.\n")

# Calculate and display portfolio
if portfolio:
    print("\n=== Your Portfolio ===")
    for symbol, quantity in portfolio.items():
        price = stock_prices[symbol]
        value = price * quantity
        total_value += value
        print(f"{symbol}: {quantity} shares @ ${price} = ${value}")
    
    print(f"\nTotal Portfolio Value: ${total_value}")
    
    # Save to file
    save = input("\nSave portfolio to file? (y/n): ").lower()
    if save == "y":
        with open("stock_portfolio/portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary\n")
            f.write("=" * 30 + "\n\n")
            for symbol, quantity in portfolio.items():
                price = stock_prices[symbol]
                value = price * quantity
                f.write(f"{symbol}: {quantity} shares @ ${price} = ${value}\n")
            f.write(f"\nTotal Portfolio Value: ${total_value}\n")
        print("Portfolio saved to portfolio.txt")
else:
    print("\nNo stocks added to portfolio.")
