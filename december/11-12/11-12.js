function toRoman(num) {

    const pairs = [
        [1000, "M"], [900, "CM"], [500, "D"], [400, "CD"],
        [100, "C"],  [90, "XC"],  [50, "L"],  [40, "XL"],
        [10, "X"],   [9, "IX"],   [5, "V"],   [4, "IV"],
        [1, "I"]
    ];

    let roman_numeral = '';

    for (const [value, symbol] of pairs) {
        while (num >= value) {
            roman_numeral += symbol;
            num -= value;
        }
    }

    console.log(roman_numeral);
    
    return roman_numeral;
}

//Tests:
toRoman(18) //should return "XVIII".
toRoman(19) //should return "XIX".
toRoman(1464) //should return "MCDLXIV".
toRoman(2025) //should return "MMXXV".
toRoman(3999) //should return "MMMCMXCIX".