def convert_to_kgs(lbs):

    text = ''
    kg = round(lbs * 0.453592, 2)
    
    if lbs != 1:
        if kg != 1:
            text = f'{lbs} pounds equals {kg:.2f} kilograms.'
        else:
            text = f'{lbs} pounds equals {kg:.2f} kilogram.'
    else:
        text = f'{lbs} pound equals {kg:.2f} kilograms.'

    print(text)

    return text

## Tests:
convert_to_kgs(1) #should return "1 pound equals 0.45 kilograms.".
convert_to_kgs(0) #should return "0 pounds equals 0.00 kilograms.".
convert_to_kgs(100) #should return "100 pounds equals 45.36 kilograms.".
convert_to_kgs(2.5) #should return "2.5 pounds equals 1.13 kilograms.".
convert_to_kgs(2.20462) #should return "2.20462 pounds equals 1.00 kilogram.".