import random
import requests

print("Look up Stock market Symbols on the Internet to find some you want to use!")
print("Here are some examples: Apple: AAPL, Amazon: AMZN, AMD: AMD, Meta: META, RCI Hospitality: RICK")

# Set up the Polygon API endpoint
base_url = "https://api.polygon.io/v2"

# Set up the API key and stock ticker symbol
api_key = "ee_JR9KvdpTlpjpL1DLUQxthjpNvBtui"
stock_symbols = []
purchases = []
cash = 15000

print("Here is how much cash you have", cash)
print("Stock owned: 0")
print("Profit made: 0")

# Define a function to get the current stock price
def get_stock_price(stock_symbol):
	global cash
	endpoint = f"{base_url}/aggs/ticker/{stock_symbol}/prev"
	params = {"apiKey": api_key}
	response = requests.get(endpoint, params=params).json()
	return response["results"][0]["c"]

# Define a function to simulate the stock data
def simulate_data(purchases):
	global cash
	current_prices = {stock: get_stock_price(stock) for stock in stock_symbols}
	for i in range(1, 21):
		for stock, amount in purchases:
			if stock not in current_prices:
				current_prices[stock] = get_stock_price(stock)
			percent_change = random.uniform(-0.2, 0.2)
			current_prices[stock] *= (1 + percent_change)
		if i == 20:
			print("End of simulation reached!")
			break
		print(f"\nYear {i}:")
		for stock in stock_symbols:
			current_price = current_prices[stock]
			current_value = current_price * purchases[stock_symbols.index(stock)][1]
			print(f"{stock}: {purchases[stock_symbols.index(stock)][1]} shares at {current_price:.2f} per share, current value is {current_value:.2f}")
		print(f"Cash remaining: {cash:.2f}")
		buy_sell = input("\nDo you want to buy more stocks (type 'buy'), sell stocks (type 'sell'), or continue to the next year (type 'next')? ")
		if buy_sell == "buy":
			stock_symbol = input("Enter the stock symbol you want to buy: ").upper()
			current_price = get_stock_price(stock_symbol)
			amount = float(input("Enter the amount you want to buy: "))
			if cash < amount * current_price:
				print("Not enough cash!")
			else:
				stock_symbols.append(stock_symbol)
				purchases.append((stock_symbol, amount))
				cash -= amount * current_price
				print(f"You bought {amount} shares of {stock_symbol} at {current_price:.2f} per share.")
		elif buy_sell == "sell":
			stock_symbol = input("Enter the stock symbol you want to sell: ").upper()
			if stock_symbol not in stock_symbols:
				print("You don't have that stock!")
			else:
				amount = float(input("Enter the amount you want to sell: "))
				index = stock_symbols.index(stock_symbol)
				if amount > purchases[index][1]:
					print("You don't have that many shares!")
				else:
					current_price = get_stock_price(stock_symbol)
					cash += amount * current_price
					purchases[index] = (stock_symbol, purchases[index][1] - amount)
					if purchases[index][1] == 0:
						stock_symbols.pop(index)
						purchases.pop(index)
					print(f"You sold {amount} shares of {stock_symbol} at {current_price:.2f} per share.")
		elif buy_sell != "next":
			print("Invalid input!")

# Ask if the user wants to sell or buy more stock
while True:
    action = input("\nDo you want to sell any of your stocks (type 'sell') or buy more stocks (type 'buy') or 'done' to finish the program? ").lower()
    if action == "sell":
        stock_symbol = input("Enter the stock symbol you want to sell: ").upper()
        while stock_symbol not in stock_symbols:
            stock_symbol = input("You don't own that stock. Please enter a valid stock symbol: ").upper()
        amount = float(input(f"How many shares of {stock_symbol} do you want to sell? "))
        while amount > purchases[stock_symbols.index(stock_symbol)][1]:
            amount = float(input(f"You don't have that many shares of {stock_symbol}. Please enter a valid amount: "))
        current_price = get_stock_price(stock_symbol)
        cash += amount * current_price
        purchases[stock_symbols.index(stock_symbol)] = (stock_symbol, purchases[stock_symbols.index(stock_symbol)][1] - amount)
        print(f"You sold {amount} shares of {stock_symbol} at {current_price:.2f} for a total of {amount * current_price:.2f}.\nYour current cash balance is {cash:.2f}")
    elif action == "buy":
        stock_symbol = input("Enter the stock symbol you want to buy: ").upper()
        while stock_symbol in stock_symbols:
            stock_symbol = input("You already own that stock. Please enter a different stock symbol: ").upper()
        current_price = get_stock_price(stock_symbol)
        amount = float(input(f"How many shares of {stock_symbol} do you want to buy? "))
        while amount * current_price > cash:
            amount = float(input(f"You don't have enough cash. Please enter a valid amount: "))
        stock_symbols.append(stock_symbol)
        purchases.append((stock_symbol, amount))
        cash -= amount * current_price
        print(f"You bought {amount} shares of {stock_symbol} at {current_price:.2f} for a total of {amount * current_price:.2f}.\nYour current cash balance is {cash:.2f}")
    elif action == "done":
        print("Thank you for playing!")
        break
    else:
        print("Invalid input. Please enter 'sell', 'buy', or 'done'.")
# Simulate the data and show the results
final_prices = simulate_data(purchases)

while True:
    action = input("What do you want to do next? Type 'sell' to sell stocks, 'buy' to buy more stocks, or 'done' to finish: ").lower()

    if action == "sell":
        stock_symbol = input("Enter the stock symbol you want to sell: ").upper()
        if stock_symbol in stock_symbols:
            amount = float(input(f"How many shares of {stock_symbol} do you want to sell? "))
            if amount <= purchases[stock_symbols.index(stock_symbol)][1]:
                current_price = get_stock_price(stock_symbol)
                cash += amount * current_price
                purchases[stock_symbols.index(stock_symbol)] = (stock_symbol, purchases[stock_symbols.index(stock_symbol)][1] - amount)
                print(f"You sold {amount} shares of {stock_symbol} at {current_price:.2f} for a total of {amount * current_price:.2f}.\nYour current cash balance is {cash:.2f}")
            else:
                print("You do not have enough shares to sell.")
        else:
            print("You do not own any shares of this stock.")

    elif action == "buy":
        if cash > 0:
            stock_symbol = input("Enter the stock symbol you want to buy: ").upper()
            current_price = get_stock_price(stock_symbol)
            print(f"The current price of {stock_symbol} is {current_price:.2f}")
            amount = float(input(f"Enter the amount you want to buy (you have {cash:.2f} available): "))
            if amount * current_price <= cash:
                stock_symbols.append(stock_symbol)
                purchases.append((stock_symbol, amount))
                cash -= amount * current_price
                print(f"You bought {amount} shares of {stock_symbol} at {current_price:.2f} for a total of {amount * current_price:.2f}.\nYour current cash balance is {cash:.2f}")
            else:
                print("You do not have enough cash to make this purchase.")
        else:
            print("You do not have any cash to make a purchase.")

    elif action == "done":
        print("Thank you for playing!")
        break
    else:
        print("Invalid input. Please enter 'sell', 'buy', or 'done'.")
print("\nFinal year results:")
for stock in stock_symbols:
    initial_price = initial_prices[stock]
    final_price = final_prices[stock]
    percent_change = (final_price - initial_price) / initial_price * 100
    tax = random.uniform(0, 0.2) * percent_change
    final_percent_change = percent_change - tax
    current_price = get_stock_price(stock)
    current_value = current_price * purchases[stock_symbols.index(stock)][1]
    print(f"{stock}: Bought for {initial_price:.2f}, current value is {current_value:.2f}, {percent_change:.2f}% (original) -> {final_percent_change:.2f}% (after tax)")
	