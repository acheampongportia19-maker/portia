#task 1
def task1():
    try:
        s = 'Hello World'
        print(s.lower())
    except Exception as e:
        print(f"task1 error:{e}")
task1()

#task 2
def task2():
    try:
        a = 'HeLLO WorLd'
        print(a. lower())
    except Exception as e:
        print(f'task2 error:{e}')
task2()

#task 3
def task3():
    try:
        b = 'Hello WORld'
        result= "".join([ch for ch in b if not ch.isupper()])
        print(result)
    except Exception as e:
        print(f"task3 error:{e}")

#task 4
def task4():
    try:
        t = 'EngiNEEr'
        upper_count = sum(1 for c in t if c.isupper())
        lower_count = sum(1 for c in t if c.islower())
        print(f'Uppercase:{upper_count}, Lowercase:{lower_count}')
    except Exception as e:
        print(f'task4 error:{e}')
task4()

#task 5
def task5():
    try:
        n = "Data-Driven@2025!"
        result = "".join([c for c in n if c.isalpha()])
        print(result)
    except Exception as e:
        print(f"task 6 error: {e}")
task5()

#task 6
def task6():
    try:
        a,b,c= 3,4,5
        sides = [a,b,c]
        s_= sum(sides)/2
        import math
        area = math.sqrt(s_*(s_-a)*(s_-b)*(s_-c))
        print(area)
    except Exception as e:
        print(f'task6 error:{e}')
task6()

#task 7
def task7():
    try:
        names=['Alice','Bob','Charlie','David']
        print('Name Table:')
        for name in names:
            print(name.ljust(10),name.rjust(12),name.center(15))
    except Exception as e:
        print(f'task7 error:{e}')
task7()

#task 8
def task8():
    try:
        s = " Hello, World! "
        s = s.strip()
        import string
        s = "".join([c for c in s if c not in string.punctuation])
        s = s.replace('',"")
        print(s)
    except Exception as e:
        print (f'task8 error: {e}')
task8()

