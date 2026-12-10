package main

import (
	"fmt"
	"math"
)

func main() {
	//fmt.Println("hi5")
	//Tests:
	convertToKgs(1)       //should return "1 pound equals 0.45 kilograms.".
	convertToKgs(0)       //should return "0 pounds equals 0.00 kilograms.".
	convertToKgs(100)     //should return "100 pounds equals 45.36 kilograms.".
	convertToKgs(2.5)     //should return "2.5 pounds equals 1.13 kilograms.".
	convertToKgs(2.20462) //should return "2.20462 pounds equals 1.00 kilogram.".

}

func convertToKgs(lbs float64) string {

	text := ""
	kg := math.Round(lbs*0.453592*100) / 100

	if lbs != 1 {
		if kg != 1 {
			text = fmt.Sprintf("%g pounds equals %.2f kilograms.", lbs, kg)
		} else {
			text = fmt.Sprintf("%g pounds equals %.2f kilogram.", lbs, kg)
		}
	} else {
		text = fmt.Sprintf("%g pound equals %.2f kilograms.", lbs, kg)
	}

	fmt.Println(text)
	return text
}
