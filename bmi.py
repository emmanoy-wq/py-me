height = float(input("enter your height"))
weight = float(input("Enter your weight"))

BMI = weight / (height /100) ** 2

if BMI <= 18.5:
    print("you are underweight", BMI)
elif BMI <= 25.5:
    print("you are healthy", BMI)
elif BMI <= 30.5:
    print("you are overweight", BMI)
elif BMI <= 40.5:
    print ("you are obese")
else:
    print("you are extremely obese and need a GP referral")