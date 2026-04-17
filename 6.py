import math

number = int(input('Введите целое число: '))
divisors = []

for i in range(1, int(math.sqrt(number)) + 1):
    if number % i == 0:
        divisors.append(i)
        if i != number // i:
            divisors.append(number // i)

print(sorted(divisors))
