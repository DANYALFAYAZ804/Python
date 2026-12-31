# Profit and Loss percentage

cost_price = float(input("Please enter the cost price here: "))
selling_price = float(input("Please enter the selling price here: "))

if selling_price > cost_price :
    print(f"The profit percentage at {cost_price} is : {(selling_price - cost_price) / cost_price * 100:.1f}%")

else:
    print(f"Loss = {(cost_price - selling_price )/ cost_price * 100:.1f}%")    