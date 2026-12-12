def to_roman(num):

    pairs = [(1000,"M"),(900,"CM"),(500,"D"),(400,"CD"),
         (100,"C"),(90,"XC"),(50,"L"),(40,"XL"),
         (10,"X"),(9,"IX"),(5,"V"),(4,"IV"),(1,"I")]

    roman_numeral = ''

    for number, roman in pairs:

        while num >= number:

            roman_numeral += roman
            num -= number

    print(roman_numeral)

    return roman_numeral

## Tests:
to_roman(18) #should return "XVIII".
to_roman(19) #should return "XIX".
to_roman(1464) #should return "MCDLXIV".
to_roman(2025) #should return "MMXXV".
to_roman(3999) #should return "MMMCMXCIX".