def speed_check(speed_mph, speed_limit_kph):

    speed_kph = speed_mph * 1.60934
    message = ''

    if speed_kph <= speed_limit_kph:
        message = 'Not Speeding'

    if speed_kph > speed_limit_kph and speed_kph <= speed_limit_kph + 5:
        message = 'Warning'

    if speed_kph > speed_limit_kph + 5:
        message = 'Ticket'


    print(message)

    return message

## Tests:
speed_check(30, 70) #should return "Not Speeding".
speed_check(40, 60) #should return "Warning".
speed_check(40, 65) #should return "Not Speeding".
speed_check(60, 90) #should return "Ticket".
speed_check(65, 100) #should return "Warning".
speed_check(88, 40) #should return "Ticket".