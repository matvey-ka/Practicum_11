input_string = input('Введите числа через пробел: ')

numbers = [int(n) for n in input_string.split()]
new_numbers = [x for x in numbers if x != 3]

print(new_numbers)
