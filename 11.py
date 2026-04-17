string = input()
command = input()

numbers = [int(x) for x in string.split()]
direction = command[0]
step = int(command[1:])
step = step % len(numbers)

if direction == 'R':
    numbers = numbers[-step:] + numbers[:-step]
elif direction == 'L':
    numbers = numbers[step:] + numbers[:step]

print(numbers)
