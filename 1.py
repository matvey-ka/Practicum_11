input_numbers = []

for i in range(10):
    number = int(input("Введите число: "))
    input_numbers.append(number)

new_numbers = [input_numbers[i - 1] + input_numbers[i + 1] for i in range(1, len(input_numbers) - 1)]

print(new_numbers)
