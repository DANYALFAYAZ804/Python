phy = float(input("Enter the Physics marks: "))
chem = float(input("Enter the Chemistry marks: "))
bio = float(input("Enter the Biology marks: "))
eng = float(input("Enter the English marks: "))
maths = float(input("Enter the Maths marks: "))

Total = 500

obtained_marks = phy + chem + bio + eng + maths

percentage = (obtained_marks / Total) * 100

print(obtained_marks)
print(Total)
print(percentage)