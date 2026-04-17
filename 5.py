input_string = input('Введите числа через пробел: ')

numbers = [int(n) for n in input_string.split()]
average = sum(numbers) / len(numbers)

print(average)
