principal_amount = float(input("Please enter the principal amount: "))
yearly_rate = float(input("Please enter the yearly interest rate (%): "))
time = float(input("Please enter the time (in years): "))

interest = (principal_amount * yearly_rate * time) / 100

print(f"The interest on {principal_amount} at {yearly_rate}% for {time} years = {interest:.2f}")
