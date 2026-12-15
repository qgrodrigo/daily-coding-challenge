# Speed Check
Given the speed you are traveling in miles per hour (MPH), and a speed limit in kilometers per hour (KPH), determine whether you are speeding and if you will get a warning or a ticket.

1 mile equals 1.60934 kilometers.
If you are traveling less than or equal to the speed limit, return "Not Speeding".
If you are traveling 5 KPH or less over the speed limit, return "Warning".
If you are traveling more than 5 KPH over the speed limit, return "Ticket".

## Tests:
speed_check(30, 70) should return "Not Speeding".
speed_check(40, 60) should return "Warning".
speed_check(40, 65) should return "Not Speeding".
speed_check(60, 90) should return "Ticket".
speed_check(65, 100) should return "Warning".
speed_check(88, 40) should return "Ticket".