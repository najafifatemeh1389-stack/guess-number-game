print('welcome to this app , try to guess secret number')
import random
while True:
    secret_number = random.randint(1, 20)
    try_counter = 0
    for i in range(5):
        guess_number = int(input("enter your number:"))
        try_counter += 1
        if 1 > guess_number or guess_number>20:
            print("your number is out of range")
        elif try_counter < 5:
            if guess_number > secret_number:
                print("lower!")
            elif guess_number < secret_number:
                print("higher!")
            elif guess_number == secret_number:
                print("you win! with :", try_counter , "of try")
                break
        elif try_counter == 5:
            if guess_number == secret_number:
                print("you win! with :", try_counter , "of try")
                break
            else:
                print("you lost! , the secret number :", secret_number)
    ans = input("1.end / 2.play again:")
    if ans == "2":
        continue
    elif ans == "1":
        print("the end of game . thank you!")
        break

