def sum_divisors(n):

    count = 0
    for i in range(1, n + 1):
        if n % i == 0:
            count += i

    print(count)
    return count

## Tests:
sum_divisors(6) #should return 12.
sum_divisors(13) #should return 14.
sum_divisors(28) #should return 56.
sum_divisors(84) #should return 224.
sum_divisors(549) #should return 806.
sum_divisors(9348) #should return 23520.