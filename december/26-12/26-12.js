function sumDivisors(n) {

    let sum = 0;

    for (let index = 1; index < n + 1; index++) {
        if (n % index == 0){
            sum += index;
        }
    }

    console.log(sum);

    return sum;
}

//  Tests:
sumDivisors(6) //should return 12.
sumDivisors(13) //should return 14.
sumDivisors(28) //should return 56.
sumDivisors(84) //should return 224.
sumDivisors(549) //should return 806.
sumDivisors(9348) //should return 23520.