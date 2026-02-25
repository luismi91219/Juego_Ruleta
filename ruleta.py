import random
lista1 = ['manzana', 'pera', 'uva', 'mango', 'piña']
lista2 = ['manzana', 'pera', 'uva', 'mango', 'piña']
lista3 = ['manzana', 'pera', 'uva', 'mango', 'piña']

random_lis1 = random.choice(lista1)
random_lis2 = random.choice(lista2)
random_lis3 = random.choice(lista3)

if random_lis1 == random_lis2 == random_lis3:
    print('ganaste')
else:
    print('perdiste')