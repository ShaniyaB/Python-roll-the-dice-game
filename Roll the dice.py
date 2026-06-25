# Ask the user (Roll the Dice?)
# If the user types Y
# Gerate 2 random numbers
# If user Types n
# Gerate Thank You message
# End The Game
# If user Types anything else
# ptint invaild choice
# Loop

import random
# loop
while True:
    Choice = input(' Roll the dice? (y/n): ').lower()
    if Choice == 'y':
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f'({die1}, {die2})')
    elif Choice == 'n':
        print('Thank you for playing!')
        break
    else:
        print('Invalid Choice!')
