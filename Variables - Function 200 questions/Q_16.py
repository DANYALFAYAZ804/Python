# Discount Percentage

original_price = float(input("Please enter the original price of the product: "))

discount_per = float(input("Please enter the discount on that product in percentage: "))

final_price = original_price * (100 - discount_per) / 100

print(f"The final discounted price of the product is : {final_price}")

