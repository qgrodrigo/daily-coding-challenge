function convertToKm(miles) {

    let km = parseFloat((miles * 1.60934).toFixed(2));

    console.log(km);
    return km;
}

//Tests:
convertToKm(1) //should return 1.61.
convertToKm(21) //should return 33.8.
convertToKm(3.5) //should return 5.63.
convertToKm(0) //should return 0.
convertToKm(0.621371) //should return 1.