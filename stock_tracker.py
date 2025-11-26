import csv
import os
STOCK_PRICES = {
    "AAPL": 180.50,
    "TSLA": 250.75,
    "GOOGL": 140.00,
    "AMZN": 175.20,
    "MSFT": 420.10
}
def get_portfolio():
    portfolio = []
    print("\n--- Enter Your Holdings ---")
    print(f"Available stocks: {', '.join(STOCK_PRICES.keys())}")
    while True:
        ticker = input("Enter Ticker (or 'done' to finish): ").strip().upper()
        if ticker == 'DONE':
            break
        if ticker not in STOCK_PRICES:
            print(f"'{ticker}' not found. Please try an available stock.")
            continue
        try:
            quantity = int(input(f"Enter Quantity for {ticker}: "))
            if quantity > 0:
                portfolio.append({
                    'ticker': ticker,
                    'quantity': quantity
                })
                print(f"Added {quantity} shares of {ticker}.")
            else:
                print("Quantity must be a positive number.")
        except ValueError:
            print("Invalid input. Please enter a whole number for quantity.")
    return portfolio
def calculate_and_report(portfolio):
    total_investment = 0.0
    print("\n" * 2)
    print("=" * 40)
    print("     PORTFOLIO VALUE SUMMARY")
    print("=" * 40)
    print(f"{'STOCK':<10}{'QTY':<10}{'PRICE':<10}{'VALUE':>10}")
    print("-" * 40)
    for item in portfolio:
        ticker = item['ticker']
        quantity = item['quantity']
        price = STOCK_PRICES[ticker] 
        value = round(quantity * price, 2)
        total_investment += value
        print(f"{ticker:<10}{quantity:<10}{price:<10.2f}{value:>10.2f}")
    print("-" * 40)
    print(f"{'TOTAL INVESTMENT':<30}{total_investment:>10.2f}")
    print("=" * 40)
    return total_investment
def save_to_csv(portfolio, total_value, filename="tracker_data.csv"):
    try:
        with open(filename, 'w', newline='') as csvfile:
            fieldnames = ['Ticker', 'Quantity', 'Price', 'Value']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            for item in portfolio:
                ticker = item['ticker']
                quantity = item['quantity']
                price = STOCK_PRICES[ticker]
                value = round(quantity * price, 2)
                writer.writerow({
                    'Ticker': ticker,
                    'Quantity': quantity,
                    'Price': price,
                    'Value': value
                })
            writer.writerow({'Ticker': 'TOTAL', 'Value': total_value})
        print(f"\nReport saved to: {os.path.abspath(filename)}")
    except Exception as e:
        print(f"Error saving file: {e}")
def main():
    portfolio = get_portfolio()
    if not portfolio:
        print("No holdings entered. Program finished.")
        return
    total = calculate_and_report(portfolio)
    save_option = input("\nSave results to CSV? (y/n): ").strip().lower()
    if save_option == 'y':
        save_to_csv(portfolio, total)
if __name__ == "__main__":
    main()