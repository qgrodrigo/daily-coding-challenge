package main

import (
	"fmt"
	"strings"
)

func main() {
	//Tests:
	isValidMessage("hello world", "hw")                                          //should return true.
	isValidMessage("ALL CAPITAL LETTERS", "acl")                                 //should return true.
	isValidMessage("Coding challenge are boring.", "cca")                        //should return false.
	isValidMessage("The quick brown fox jumps over the lazy dog.", "TQBFJOTLD")  //should return true.
	isValidMessage("The quick brown fox jumps over the lazy dog.", "TQBFJOTLDT") //should return false.
}

func isValidMessage(message string, validator string) bool {

	message = strings.ToLower(message)
	validator = strings.ToLower(validator)
	messageWords := strings.Fields(message)
	wordKey := ""
	isValid := true

	for _, word := range messageWords {
		wordKey += string(word[0])
	}

	if validator != wordKey {
		isValid = false
	}

	fmt.Println(isValid)

	return isValid
}
