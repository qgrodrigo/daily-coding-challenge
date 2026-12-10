function convertToKgs(lbs) {

    let text = '';
    const kg = Math.round(lbs * 0.453592 * 100) / 100;

    if (lbs !== 1) {
        if (kg !== 1) {
            text = `${lbs} pounds equals ${kg.toFixed(2)} kilograms.`;
        } else {
            text = `${lbs} pounds equals ${kg.toFixed(2)} kilogram.`;
        }
    } else {
        text = `${lbs} pound equals ${kg.toFixed(2)} kilograms.`;
    }

    console.log(text);
    return text;
}

//Tests:
convertToKgs(1) //should return "1 pound equals 0.45 kilograms.".
convertToKgs(0) //should return "0 pounds equals 0.00 kilograms.".
convertToKgs(100) //should return "100 pounds equals 45.36 kilograms.".
convertToKgs(2.5) //should return "2.5 pounds equals 1.13 kilograms.".
convertToKgs(2.20462) //should return "2.20462 pounds equals 1.00 kilogram.".

