package main

import "fmt"

func main() {
	//  Tests:
	sumDivisors(6)    //should return 12.
	sumDivisors(13)   //should return 14.
	sumDivisors(28)   //should return 56.
	sumDivisors(84)   //should return 224.
	sumDivisors(549)  //should return 806.
	sumDivisors(9348) //should return 23520.
}

func sumDivisors(n int) int {

	sum := 0

	for i := 1; i <= n; i++ {
		if n%i == 0 {
			sum += i
		}
	}

	fmt.Println(sum)

	return sum
}
