Guesing_number=6
number_of_count=0
guesing_limit=8
while number_of_count < guesing_limit:
    name = input('enter your name: ')
    num = int(input('enter a number: '))
    if num == Guesing_number:
        print('congratulation!')
        break
    else:
        print('try again')
   