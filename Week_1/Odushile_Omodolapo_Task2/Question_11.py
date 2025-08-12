# 11- Nigerian Currency Coverter (Very Advanced)
print("\n11. Nigerian Currency Coverter (Very Advanced)\n")
amount = float(input("How much are you converting in naira?: "))
exchange_rate_USD = float(input("What is the current exchange rate in US Dollars?: "))
exchange_rate_GBP = float(input("What is the current exchange rate in British Pounds?: "))

# Conversion
naira_to_usd = amount / exchange_rate_USD
naira_to_gbp = amount / exchange_rate_GBP

# Print Result
print("\n\tCurrency Conversion Result")
print(f"\nCurrency\t\t\tAmount")
print(f"\nNaira\t\t\t#{amount:,.2f}k")
print(f"\nUS Dollars\t\t${naira_to_usd:,.2f}")
print(f"\nBritish Pounds\t\t{naira_to_gbp:,.2f} GBP")