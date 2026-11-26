package main

import (
	"fmt"
	"slices"
)

func main() {
	//Tests:
	isFizzBuzz([]interface{}{1, 2, "Fizz", 4})                                                                                                                                                                                                                                                                                           //should return true.
	isFizzBuzz([]interface{}{1, 2, 3, 4})                                                                                                                                                                                                                                                                                                //should return false.
	isFizzBuzz([]interface{}{1, 2, "Fizz", 4, "Buzz", 7})                                                                                                                                                                                                                                                                                //should return false.
	isFizzBuzz([]interface{}{1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "FizzBuzz"})                                                                                                                                                                                                                         //should return false.
	isFizzBuzz([]interface{}{1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "Fizz"})                                                                                                                                                                                                                             //should return false.
	isFizzBuzz([]interface{}{1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, "Buzz"})                                                                                                                                                                                                                             //should return false.
	isFizzBuzz([]interface{}{1, 2, "Fizz", 4, "Buzz", "Fizz", 7, 8, "Fizz", "Buzz", 11, "Fizz", 13, 14, "FizzBuzz", 16, 17, "Fizz", 19, "Buzz", "Fizz", 22, 23, "Fizz", "Buzz", 26, "Fizz", 28, 29, "FizzBuzz", 31, 32, "Fizz", 34, "Buzz", "Fizz", 37, 38, "Fizz", "Buzz", 41, "Fizz", 43, 44, "FizzBuzz", 46, 47, "Fizz", 49, "Buzz"}) //should return true.
}

func isFizzBuzz(sequence []interface{}) bool {

	integers := []interface{}{}

	for i := 1; i <= len(sequence); i++ {
		if i%3 == 0 && i%5 == 0 {
			integers = append(integers, "FizzBuzz")
		} else {
			if i%3 == 0 {
				integers = append(integers, "Fizz")
			} else if i%5 == 0 {
				integers = append(integers, "Buzz")
			} else {
				integers = append(integers, i)
			}
		}
	}

	isEquals := slices.Equal(integers, sequence)

	fmt.Println(isEquals)

	return isEquals
}
