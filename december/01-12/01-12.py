def convert_to_km(miles):

    km = round(miles * 1.60934, 2)

    km = int(km) if km == int(km) else km

    print(km)

    return km

## Tests:
convert_to_km(1) #should return 1.61.
convert_to_km(21) #should return 33.8.
convert_to_km(3.5) #should return 5.63.
convert_to_km(0) #should return 0.
convert_to_km(0.621371) #should return 1.