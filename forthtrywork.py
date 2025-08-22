def num():
    try:
        num = int(input('enter number: '))
        print(f'multilication tabel for {num}: ')
        for i in range(1, 13):

            print(f'{num} * (i)={num*i}')
    except num>14:
        print('not available')
num()