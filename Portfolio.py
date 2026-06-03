import csv

# 1. Hardcoded dictionary to define stock prices
STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 420,
    "AMZN": 175
}

def main():
    print("___ Welcome to the Stock Portfolio Tracker ___")
    print("Available stocks and their prices:")
    for stock, price in STOCK_PRICES.items():
        print(f"- {stock}: ${price}")
    print("_______________________________________________")

    portfolio = {}
    
    # 2. User inputs stock names and quantity
    while True:
        ticker = input("\nEnter the stock ticker you own (or type 'done' to finish): ").upper().strip()
        
        if ticker == 'DONE':
            break
            
        if ticker not in STOCK_PRICES:
            print(f"Sorry, '{ticker}' is not in our system. Please choose from the available stocks.")
            continue
            
        try:
            quantity = int(input(f"How many shares of {ticker} do you own? "))
            if quantity < 0:
                print("Quantity cannot be negative.")
                continue
                
            # Add or update quantity in the portfolio
            portfolio[ticker] = portfolio.get(ticker, 0) + quantity
        except ValueError:
            print("Invalid input. Please enter a whole number for the quantity.")

    if not portfolio:
        print("\nYour portfolio is empty. Goodbye!")
        return

    # 3. Calculate and display total investment value
    print("\n___ Portfolio Summary ___")
    total_portfolio_value = 0
    portfolio_rows = [] # Keeping track of data for file exporting
    
    for ticker, qty in portfolio.items():
        price = STOCK_PRICES[ticker]
        total_value = qty * price
        total_portfolio_value += total_value
        portfolio_rows.append([ticker, qty, price, total_value])
        
        print(f"{ticker}: {qty} shares @ ${price} each = ${total_value}")
        
    print(f"\nTotal Investment Value: ${total_portfolio_value}")
    print("_______________________________________")

    # 4. Optional: Save the result to a file (.csv format)
    save_choice = input("Would you like to save this summary to a CSV file? (yes/no): ").lower().strip()
    
    if save_choice in ['yes', 'y']:
        filename = "portfolio_summary.csv"
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                # Write header row
                writer.writerow(["Stock Ticker", "Quantity", "Price per Share", "Total Value"])
                # Write data rows
                writer.writerows(portfolio_rows)
                # Write total summary
                writer.writerow([])
                writer.writerow(["Total Portfolio Value", "", "", f"${total_portfolio_value}"])
                
            print(f"Successfully saved to '{filename}'!")
        except Exception as e:
            print(f"An error occurred while saving the file: {e}")
    else:
        print("Summary not saved. Thank you for using the tracker!")

if __name__ == "__main__":
    main()