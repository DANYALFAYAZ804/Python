p = float(input("Please enter your principal amount: "))
t = float(input("Please enter the time of interest: "))
r = float(input("Please enter your interset: "))

a = p*(1+r/100)**t

ci = a - p

print(f"Your total amount is: {a}")
print(f"Your compound interest is: {round(ci,2)}")