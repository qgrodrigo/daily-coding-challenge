def is_fizz_buzz(sequence):

    integers = []
    
    for i in range(1, len(sequence) + 1):
    
        if i % 3 == 0 and i % 5 == 0:
                integers.append('FizzBuzz')
        else: 
            if i % 3 == 0:
                integers.append('Fizz')
            elif i % 5 == 0:
                integers.append('Buzz')
            else:
                integers.append(i)

    is_equals = True
    if integers != sequence:
        is_equals = False

    print(is_equals)

    return is_equals

## Tests:
is_fizz_buzz([1, 2, "Fizz", 4]) #should return True.
is_fizz_buzz([1, 2, 3, 4]) #should return False.
is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", 7]) #should return False.
is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "FizzBuzz"]) #should return False.
is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "Fizz"]) #should return False.
is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "Buzz"]) #should return False.
is_fizz_buzz([1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz", "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz", 31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41, "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"]) #should return True.