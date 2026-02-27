weight = float(input("Type your weight in kg"))

height = float(input("Type your height in metres"))

bmi = weight / (height**2)

print(f"Your bmi is {bmi}")

if (bmi <= 18.4):

    print("You are underweight")

elif (bmi <= 24.9):

    print("You are healthy")

elif (bmi <= 29.9):

    print("You are overweight")

else:

    print("You are obese")