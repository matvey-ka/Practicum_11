def convert_to_list(input_string):
    '''
    Function to convert input string to list and sort
    :param input_string: input string
    :return: string
    '''
    symbols = list(input_string)
    symbols.sort()
    new_string = ''.join(symbols)
    return new_string


input_string = input()
result = convert_to_list(input_string)

print(result)
