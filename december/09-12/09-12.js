function mostFrequent(arr) {
    const uniqueElements = new Set();
    const countWords = [];

    for (const element of arr) {
        uniqueElements.add(element);
    }

    for (const element of uniqueElements) {
        const count = arr.filter(x => x === element).length; // equivale a arr.count(element)
        countWords.push(count);
    }

    const maxCount = Math.max(...countWords);
    const maxCountElement = [...uniqueElements][countWords.indexOf(maxCount)];

    console.log(maxCountElement);
    return maxCountElement;
}
//Tests:
mostFrequent(["a", "b", "a", "c"]) //should return "a".
mostFrequent([2, 3, 5, 2, 6, 3, 2, 7, 2, 9]) //should return 2.
mostFrequent([true, false, "false", "true", false]) //should return false.
mostFrequent([40, 20, 70, 30, 10, 40, 10, 50, 40, 60]) //should return 40.