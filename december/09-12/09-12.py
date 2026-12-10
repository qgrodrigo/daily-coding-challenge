def most_frequent(arr):

    unique_elements = set()
    count_words = []

    for element in arr:
        unique_elements.add(element)

    for element in unique_elements:
        count = arr.count(element)  
        count_words.append(count)

    max_count = max(count_words)
    max_count_element = list(unique_elements)[(count_words.index(max_count))]
    
    print(max_count_element)
    
    return max_count_element

## Tests:
most_frequent(["a", "b", "a", "c"]) #should return "a".
most_frequent([2, 3, 5, 2, 6, 3, 2, 7, 2, 9]) #should return 2.
most_frequent([True, False, "False", "True", False]) #should return False.
most_frequent([40, 20, 70, 30, 10, 40, 10, 50, 40, 60]) #should return 40.