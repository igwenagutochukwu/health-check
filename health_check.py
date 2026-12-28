name = input("what is your name? ").strip().title()

age = int(input("what is your age? "))

weight = float(input("what is your weight in kg? "))

height = float(input("what is your height in meters? "))

bmi = round(weight / (height ** 2), 2)

water = int(input("How many glasses of water did you drink today? "))

sleep = float(input("How many hours did you sleep last night? "))

steps = int(input("How many steps did you walk today? "))

systolic = int(input("What is your systolic blood pressure? "))

diastolic = int(input("What is your diastolic blood pressure? "))

temperature = float(input("What is your body temperature in Celsius? "))

print(f"Hello, {name}!")

print(f"Age: {age}")

print(f"Your BMI is: {bmi}")

match bmi:
    case bmi if bmi < 18.5:
        print("You are underweight")
    case bmi if 18.5 <= bmi < 25:
        print("You are normal weight")
    case bmi if 25 <= bmi < 30:
        print("You are overweight")
    case bmi if bmi >= 30:
        print("You are obese")

if water < 8:
    print(f"Water today: {water} glasses, you need {8 - water} more")   
else:
    print(f"Water today: {water} glasses, you have met your daily water intake")

if sleep < 8:
    print(f"Sleep last night: {sleep} hours, you need {8 - sleep} more")
else:
    print(f"Sleep last night: {sleep} hours, you have met your daily sleep requirement")

print(f"If you walk like this for 7 days: {steps * 7} steps")

print(f"If you walk like this for 30 days: {steps * 30} steps")

if systolic > 180 or diastolic > 120:
    print(f"Your blood pressure is: {systolic}/{diastolic} mmHg, this is a hypertensive crisis, seek emergency care immediately.")
elif systolic >= 140 or diastolic >= 90:
    print(f"Your blood pressure is: {systolic}/{diastolic} mmHg, this is stage 2 hypertension, please consult a healthcare provider.")
elif systolic >= 130 or diastolic >= 80:
    print(f"Your blood pressure is: {systolic}/{diastolic} mmHg, this is stage 1 hypertension, please consult a healthcare provider.")
elif systolic >= 120 and diastolic < 80:
    print(f"Your blood pressure is: {systolic}/{diastolic} mmHg, this is elevated blood pressure, please monitor your blood pressure and consult a healthcare provider if it persists.")
else:
    print(f"Your blood pressure is: {systolic}/{diastolic} mmHg, this is within the normal range.")


if temperature >= 40:
    print(f"Your body temperature is: {temperature}°C, you have a very high fever. Please seek emergency care immediately.")
elif temperature >= 39.5:
    print(f"Your body temperature is: {temperature}°C, you have a high fever. Please you need urgent medical attention.")
elif temperature >= 38 and (age < 5 or age >= 65):
    print(f"Your body temperature is: {temperature}°C, you have a higher risk fever. Please seek see a doctor promptly.")
elif temperature >= 38.5:
    print(f"Your body temperature is: {temperature}°C, you have a moderate fever. Please consult a healthcare provider.")
elif temperature >= 37.5:
    print(f"Your body temperature is: {temperature}°C, you have a mild fever. Please rest and monitor your symptoms and consult a healthcare provider if it persists.")
elif temperature < 35:
    print(f"Your body temperature is: {temperature}°C, your temperature is too low. Please seek medical attention.")
else:
    print(f"Your body temperature is: {temperature}°C, your temperature is normal. Please continue to monitor your health.")
