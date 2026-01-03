import random
num_to_guess = random.randint(1,100)
while True:
  user_choice = int(input("enter your choice between 1 to 100:(1,100)"))
  if user_choice<num_to_guess:
    print("you are to low")
  if user_choice>num_to_guess:
    print("you are too high")
  if user_choice==num_to_guess:
    print("you guess the correct answer wow congratulation!!!")
    break
  ValueError:
print("you need to enter the integer not other data type")

                  