function speedCheck(speedMph, speedLimitKph) {

    const speedKph = speedMph * 1.60934;
    let message = '';

    if (speedKph <= speedLimitKph){
        message = 'Not Speeding';
    }

    if (speedKph > speedLimitKph && speedKph <= speedLimitKph + 5){
        message = 'Warning';
    }

    if (speedKph > speedLimitKph + 5){
        message = 'Ticket';
    }

    console.log(message);

    return message;
}

//Tests:
speedCheck(30, 70) //should return "Not Speeding".
speedCheck(40, 60) //should return "Warning".
speedCheck(40, 65) //should return "Not Speeding".
speedCheck(60, 90) //should return "Ticket".
speedCheck(65, 100) //should return "Warning".
speedCheck(88, 40) //should return "Ticket".