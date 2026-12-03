package main

import (
	"fmt"
	"strings"
	"unicode"
)

func main() {

	//Tests:
	toSnake("helloWorld")                  //should return "hello_world".
	toSnake("myVariableName")              //should return "my_variable_name".
	toSnake("freecodecampDailyChallenges") //should return "freecodecamp_daily_challenges".
}

func toSnake(camel string) string {

	snakeCase := ""

	for _, char := range camel {
		if unicode.IsUpper(char) {
			snakeCase += "_" + strings.ToLower(string(char))
		} else {
			snakeCase += strings.ToLower(string(char))
		}
	}

	fmt.Println(snakeCase)

	return snakeCase
}
