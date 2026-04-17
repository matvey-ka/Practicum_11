def count_holes(cleared_string):
    '''
    Function to count the number of letters with holes
    :param cleared_string: string without spaces
    :return: number of letters with holes
    '''
    hole_letters = 'abdegopq'
    return sum(1 for char in string if char in hole_letters)


def count_no_holes(cleared_string):
    '''
    Function to count the number of letters without holes
    :param cleared_string: string without spaces
    :return: number of letters without holes
    '''
    return len(string) - count_holes(string)


def get_hole_words(string, min_holes=2):
    '''
    Function to find wors with holes
    :param string: raw string
    :param min_holes: minimum number of holes required
    :return: list of words with minimum number of holes
    '''
    hole_letters = 'abdegopq'
    words = string.split()
    result = []
    for word in words:
        holes = sum(1 for letter in word if letter in hole_letters)
        if holes >= min_holes:
            result.append(word)
    return result


string = input()
cleared_string = string.replace(' ', '')

print(count_holes(cleared_string))
print(count_no_holes(cleared_string))
print(get_hole_words(string))
