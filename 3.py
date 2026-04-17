input_string = input('Введите предложение: ')
new_string = ''

for char in input_string:
    new_string += ' ' if char in '.,!?;:-()"\'' else char

words = new_string.split()

print(words)
