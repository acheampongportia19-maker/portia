#task 1
def task1():
    try:
        integer = 40
        float1 = 16.8
        string = 'blessing'
        boolean = True
        print(type(integer))
        print(type(float1))
        print(type(string))
        print(type(boolean))
    except Exception as e:
        print(f'task1 error:{e}')
task1()

#task 2
def task2():
    try:
        fl = 19.99
        inte = 50
        st = 50
        print(int(fl), 'the type is',type(int(fl)))
        print(str(inte),'the type is', type(str(inte)))
        print(float(st), 'the type is', type(float(st)))
    except Exception as e:
        print(f'task2 error:{e}')
task2()

#task 3
def task3():
    try:
        firstName = input('enter your first name: ')
        lastName = input('enter your last name: ')
        print('hello', firstName, lastName+'!')
    except Exception as e:
        print(f'task3 error:{e}')
task3()

#task 4
def task4():
    try:
        age = 20
        print('You are' + str(age) + ' years old')
    except age is 40:
        print(error)
task4()

#task 5
def task5():
    try:
        favouriteWord = input('enter your favorite word: ')
        repitition = int(input ('enter how many times to repeat it: '))
        print((favouriteWord + ' ' )* repitition)
    except Exception as e:
        print(error) 
task5()

#task 6
#print('hello..............syntax error
#int('abc')...............value error
#'age'+ 10................type error
