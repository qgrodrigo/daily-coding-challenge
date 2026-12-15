package main

import "fmt"

func main() {
	//Tests:
	speedCheck(30, 70)  //should return "Not Speeding".
	speedCheck(40, 60)  //should return "Warning".
	speedCheck(40, 65)  //should return "Not Speeding".
	speedCheck(60, 90)  //should return "Ticket".
	speedCheck(65, 100) //should return "Warning".
	speedCheck(88, 40)  //should return "Ticket".
}

func speedCheck(speedMph int64, speedLimitKph int64) string {

	speedKph := float64(speedMph) * 1.60934
	var message string

	if speedKph <= float64(speedLimitKph) {
		message = "Not Speeding"
	}

	if speedKph > float64(speedLimitKph) && speedKph <= float64(speedLimitKph)+5 {
		message = "Warning"
	}

	if speedKph > float64(speedLimitKph)+5 {
		message = "Ticket"
	}

	fmt.Println(message)

	return message
}
