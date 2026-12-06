function difference(arr1, arr2) {

    let copyArr1 = Array.from(arr1);
    let copyArr2 = Array.from(arr2);

    for (let i = copyArr1.length - 1; i >= 0; i--) {
        const element = copyArr1[i];
        if (copyArr2.includes(element)) {
            copyArr1.splice(i, 1);
            copyArr2.splice(copyArr2.indexOf(element), 1);
        }
}
    
    const symetricDiff = copyArr1.concat(copyArr2);
    
    console.log(symetricDiff);

    return symetricDiff;
}

//Tests:
difference([1, 2, 3], [3, 4, 5]) //should return [1, 2, 4, 5].
difference(["a", "b"], ["c", "b"]) //should return ["a", "c"].
difference([1, "a", 2], [2, "b", "a"]) //should return [1, "b"].
difference([1, 3, 5, 7, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9]) //should return [2, 4, 6, 8].