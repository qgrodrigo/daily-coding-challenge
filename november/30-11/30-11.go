package main

import (
	"fmt"
	"strings"
)

func main() {
	//Tests:
	detectAI("The quick brown fox jumped over the lazy dog.")                  //should return "Human".
	detectAI("The hypersonic brown fox - jumped (over) the lazy dog.")         //should return "Human".
	detectAI("Yes - you're right! I made a mistake there - let me try again.") //should return "AI".
	detectAI("The extraordinary students were studying vivaciously.")          //should return "AI".
	detectAI("The (excited) student was (coding) in the library.")             //should return "AI".
}

func detectAI(text string) string {

	hyphenCount := strings.Count(text, "-")
	bracketsCount := strings.Count(text, "()")

	longWords := 0
	writer := "Human"

	for _, word := range strings.Fields(text) {
		if len(word) >= 7 {
			longWords += 1
		}
	}

	if hyphenCount >= 2 || bracketsCount >= 2 || longWords >= 3 {
		writer = "AI"
	}

	fmt.Println(writer)

	return writer
}
