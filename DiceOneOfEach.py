# from DieBase import Die
import random
import time

repeat = 1000

rolled = []
rolls_rec = []
tot_rolls = 0
# die = Die()

# play = True
for i in range(repeat):
# while play:
    num_rolls = 0
    while len(rolled) < 6:
        # new_roll = die.roll()
        new_roll = random.randint(1,6)
        if not new_roll in rolled:
            rolled.append(new_roll)
        print(new_roll)
        num_rolls += 1
        tot_rolls += 1

    print('I rolled the die', num_rolls, 'times and got the numbers in this order:')
    for i in rolled:
        print(i, end= ' ')
    print()

#     if num_rolls == 6:
#         play = False

avg_rolls = tot_rolls / repeat

print('The total number of rolls was', tot_rolls)
print('The average number of rolls was', avg_rolls)
input('Press the enter key to exit...')