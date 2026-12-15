package main

import (
	"fmt"
	"strings"
)

func main() {
	//Tests:
	titleCase("hello world")                 //should return "Hello World".
	titleCase("the quick brown fox")         //should return "The Quick Brown Fox".
	titleCase("JAVASCRIPT AND PYTHON")       //should return "Javascript And Python".
	titleCase("AvOcAdO tOAst fOr brEAkfAst") //should return "Avocado Toast For Breakfast".
}

func titleCase(title string) string {

	words := strings.Split(title, " ")
	for i, word := range words {
		if word == "" {
			continue
		}
		words[i] = strings.ToUpper(word[:1]) + strings.ToLower(word[1:])
	}

	fmt.Println(strings.Join(words, " "))

	return strings.Join(words, " ")
}
