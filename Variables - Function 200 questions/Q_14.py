# Compound Interest

principal_amount = float(input("Please enter the principal amount here: "))
rate = float(input("Enter the amount of interest rate which is applying on your amount in % : "))
time = float(input("Enter the the time which is passed on your money in years: "))

amount = principal_amount * (1 + rate / 100) ** time

compound_interest = amount - principal_amount

print(f"The compound interest on your {principal_amount} in {time} years with {rate}% is  = {compound_interest:.2f}")