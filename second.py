#task 1
s = 'Hello World'
print(s.lower())

#task 2
a = 'HeLLO WorLd'
print(a. lower())

#task 3
b = 'Hello WORld'
result= "".join([ch for ch in b if not ch.isupper()])
print(result)

#task 4
t = 'EngiNEEr'
upper_count = sum(1 for c in t if c.isupper())
lower_count = sum(1 for c in t if c.islower())
print(f'Uppercase:{upper_count}, Lowercase:{lower_count}')

#task 5
n = "Data-Driven@2025!"
result = "".join([c for c in n if c.isalpha()])
print(result)

#task 6
a,b,c= 3,4,5
sides = [a,b,c]
s_= sum(sides)/2
import math
area = math.sqrt(s_*(s_-a)*(s_-b)*(s_-c))
print(area)

#task 7
names=['Alice','Bob','Charlie','David']
print('Name Table:')
for name in names:
    print(name.ljust(10),name.rjust(12),name.center(15))

#task 8
s = " Hello, World! "
s = s.strip()
import string
s = "".join([c for c in s if c not in string.punctuation])
s = s.replace('',"")
print(s)