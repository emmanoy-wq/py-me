age = int(input("Enter your age: "))
is_student = input("Are you a student? (True/False): ").lower() == "true"
if (age < 18 or age >= 65) or is_student:
    print("You are eligible for a discount!")
else: 
    print("you are not Eligible for a discount")