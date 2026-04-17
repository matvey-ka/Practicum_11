input_string = input('Введите числа через пробел: ')

numbers = [int(n) for n in input_string.split()]
even_sum = sum(x for x in numbers if x % 2 == 0)
odd_sum = sum(x for x in numbers if x % 2 != 0)

print(f'Сумма чётных чисел: {even_sum}')
print(f'Сумма нечётных чисел: {odd_sum}')
