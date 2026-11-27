
# print(3%3+(3*3)/3)
# is_winning =True
# bmi = 84 /1.65 ** 2
# score = 10
# score += 1
# print(score)
# print(round(bmi,3))

#tip calculator

print("Welcome to the tip calculator!")
total_bill = float(input("What was the total bill? $"))
tip = input("How much tip would you like to give? 10, 12, or 15? ")
people_of_split = input("How many people to split the bill? ")
tip_percent = float(tip) / 100
result =(total_bill+(total_bill*tip_percent))/int(people_of_split)
print(f"Each person should pay: ${round(result,2)}")