string_1 = input()
string_2 = input()
start_index = int(input())
end_index = int(input())

list_1 = [int(x) for x in string_1.split()]
list_2 = [int(x) for x in string_2.split()]

slice = list_1[start_index:end_index + 1]
slice.reverse()
list_2.extend(slice)
del list_1[start_index:end_index + 1]

print(list_1)
print(list_2)
