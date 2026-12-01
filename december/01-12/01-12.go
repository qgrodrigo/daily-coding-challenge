package main

import (
	"fmt"
	"math"
)

func main() {

	//Tests:
	convertToKm(1)        //should return 1.61.
	convertToKm(21)       //should return 33.8.
	convertToKm(3.5)      //should return 5.63.
	convertToKm(0)        //should return 0.
	convertToKm(0.621371) //should return 1.
}

func convertToKm(miles float64) any {

	km := math.Round(miles*1.60934*100) / 100

	if km == math.Trunc(km) {
		fmt.Println(km)
		return int(km)
	}

	fmt.Println(km)
	return km
}
