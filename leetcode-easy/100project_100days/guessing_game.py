import random
#guessing game

def numbers_game():
    random_number = random.randint(0,10)
    while True :
        ask_user = int(input("Enter a number for guessing game :"))
        if random_number > ask_user:
            print("Too Low")
        elif random_number < ask_user:
            print("Too high")
        else:
            print(f"a number is {random_number} you correct")
            break

numbers_game()
