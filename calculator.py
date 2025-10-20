#get revenue from user
revenue = float(input("Enter the total revenue: $"))

#get costs from user
costs = float(input("Enter the total amount of costs: $"))

#calculate profit
profit = revenue - costs

#calculate profit margin percentage
margin = (profit / revenue) * 100

#print results
print("\n--- Financial Summary ---")
print(f"Revenue: ${revenue:,.2f}")
print(f"Costs: ${costs:,.2f}")
print(f"Profit: ${profit:,.2f}")
print(f"Profit Margin: {margin:.2f}%")