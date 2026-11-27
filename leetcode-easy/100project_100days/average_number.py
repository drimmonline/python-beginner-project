input_number = int(input("Enter amount of number :"))

total_number = 0

for n in range(input_number):
    number = float(input("Enter number for calculate: "))
    total_number += number

average = total_number/input_number

print(f"average of {input_number} = {average}")