"""
If a cost price and selling price of and item is input
through the keyword ,wap to determine weather the seller
has made profit or loss or no profit no loss.And also
determine how much profit or loss he made
"""
cost_price=int(input("Enter the cost price:"))
selling_price=int(input("Enter the selling price:"))

if selling_price>cost_price:
    profit=selling_price-cost_price
    print("We have made a profit of",profit)

else:
    loss=cost_price-selling_price
    print("We have a made a loss of",loss)