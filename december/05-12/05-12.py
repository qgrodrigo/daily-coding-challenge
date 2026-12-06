def difference(arr1, arr2):

    copy_arr1 = arr1.copy()
    copy_arr2 = arr2.copy()

    for element in arr1:
        if element in arr2:
            copy_arr1.remove(element)
            copy_arr2.remove(element)

    symetric_diff = copy_arr1 + copy_arr2
    print(symetric_diff)

    return symetric_diff

## Tests:
difference([1, 2, 3], [3, 4, 5]) #should return [1, 2, 4, 5].
difference(["a", "b"], ["c", "b"]) #should return ["a", "c"].
difference([1, "a", 2], [2, "b", "a"]) #should return [1, "b"].
difference([1, 3, 5, 7, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9]) #should return [2, 4, 6, 8].