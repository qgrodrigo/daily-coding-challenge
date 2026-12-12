package main

import "fmt"

func main() {
	//Tests:
	toRoman(18)   //should return "XVIII".
	toRoman(19)   //should return "XIX".
	toRoman(1464) //should return "MCDLXIV".
	toRoman(2025) //should return "MMXXV".
	toRoman(3999) //should return "MMMCMXCIX".
}

func toRoman(num int) string {

	pairs := [][2]any{{1000, "M"}, {900, "CM"}, {500, "D"}, {400, "CD"},
		{100, "C"}, {90, "XC"}, {50, "L"}, {40, "XL"},
		{10, "X"}, {9, "IX"}, {5, "V"}, {4, "IV"},
		{1, "I"},
	}

	var roman_numeral string

	for _, p := range pairs {
		value := p[0].(int)
		symbol := p[1].(string)
		for num >= value {
			roman_numeral += symbol
			num -= value
		}
	}

	fmt.Println(roman_numeral)

	return roman_numeral
}
