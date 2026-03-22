W = float(input("Enter your weight in kg: "))
H = float(input("Enter your height in cm: "))
BMI = W / (H/100)**2
print("Your BMI is: ", BMI)
if BMI < 18.5:
    print("You are underweight.")
elif BMI >= 18.5 and BMI < 25:
    print("You are normal weight.")
elif BMI >= 25 and BMI < 30:
    print("You are overweight.")
else:
    print("You are obese.")
