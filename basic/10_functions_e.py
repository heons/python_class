"""
3. Accept number from user and print only odd numbers from 0 to the user input number
e.g. when user input is 5, the printed result would be
1
3
5
 - Hint1: Use this to accept the number
   n = int(input("Please enter number "))
 - Hint2: Use 'for' loop
 - Hint3: Use range()
"""
n = int(input("Please enter number "))
# n = input("Please enter number ")
# print(type(n))
def print_all_odds(num):
  for x in range(num + 1):
      if x % 2 == 1:
          print(x)

print_all_odds(n)

"""
4. Accept number from user and calculate the sum of all number from 1 to a given number
 - Hint1: Use this to accept the number
   n = int(input("Please enter number "))
 - Hint2: Use 'for' loop
 - Hint3: Use range()
"""



"""
1. In your guess_number_game.
1.1. Fix any typo errors.
1.2. Update string in print() functions with ‘formatted string’. There are four of them.
    e.g. print('Nope, your wrong ' + myName +'!’) —> print(f'Nope, your wrong {myName}!')
1.3. Update the game by wrapping the code with a function.
    hint: def guess_number_game(myName):
1.4.(Optional) Provide information about how many chances left on each guess trial.
   e.g. Take A guess. You have 6 chances left.
        Take A guess. You have 5 chances left.
        …
"""
import random
for x in range(10):
  number = random.randint(1, 20)
  print(number)

