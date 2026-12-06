import random


def guess(user_guess, secret_number):
  if user_guess == secret_number:
    print(user_guess, secret_number)
    print("correct")
    return True
  elif user_guess > secret_number:
    print("TOO HIGH")
  else:
    print("too low")
  return False


print("guess 1-10 number")
secret_number = random.randint(1, 10)

while True:
  user_guess = int(input("number: "))
  if guess(user_guess, secret_number):
    break
