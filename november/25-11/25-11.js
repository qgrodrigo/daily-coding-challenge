function fizzBuzz(n) {

    let integers = [];

    for(let i=1; i < n+1; i++){
        if (i % 3 == 0 && i % 5 == 0){
            integers.push('FizzBuzz');
        }else{
            if (i % 3 == 0){
                integers.push('Fizz');
            }else if(i % 5 == 0){
                integers.push('Buzz');
            }else{
                integers.push(i);
            }
        }
    }

    console.log(integers);

    return integers;
}

//Tests:
fizzBuzz(2) //should return [1, 2].
fizzBuzz(4) //should return [1, 2, "Fizz", 4].
fizzBuzz(8) //should return [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8].
fizzBuzz(20) //should return [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz"].
fizzBuzz(50) //should return [1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz", "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz", 31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41, "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"].