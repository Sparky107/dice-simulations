import random

do_this_times = 1000

dice = []
num = 0
rolls = 0
rolls_total = 0
rolls_list = []
rolls_list_str = []
matching = 0

user_cont = ''

while rolls != 1:

    matching = 0
    rolls = 0

    while matching < 5:
        matching = 0

        for i in range(5):
            dice.append(random.randint(1, 6))

        num = dice[0]

        for i in dice:
            print(i, end= ' ')

            if i == num:
                matching += 1
                # print('all_same = True')
            else:
                pass
                # print('all_same = False')

        rolls += 1
        rolls_total += 1

        dice.clear()

        print()

    print('I rolled the dice', rolls, 'times.')
    rolls_list.append(rolls)
    rolls_list_str.append(f'{len(rolls_list)}. {rolls}')

    print('You have done this', len(rolls_list), 'times.')

    # user_cont = input('\n\nPress the enter key to continue...')


for i in rolls_list_str:
    print(i)

print('The total number of rolls is', rolls_total)
print('The average of all the rolls is', round(rolls_total / len(rolls_list), 1))


input('\n\nPress the enter key to exit...')