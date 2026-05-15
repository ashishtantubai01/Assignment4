"""
Problem 53 - Combinatoric Selections

The value of nCr can be calculated using:

nCr = n! / (r! * (n-r)!)

It is not until n = 23 that a value exceeds one million.

The program counts how many values of nCr are greater than one million
for values of n from 1 to 100.
"""

import math

# variable to store total count
count = 0

# checking all values from 1 to 100
for n in range(1, 101):

    # loop for different values of r
    for r in range(0, n + 1):

        # calculating factorial values
        factorial_n = math.factorial(n)
        factorial_r = math.factorial(r)
        factorial_n_r = math.factorial(n - r)

        # calculating nCr value
        ncr = factorial_n // (factorial_r * factorial_n_r)

        # checking if nCr is greater than one million
        if ncr > 1000000:

            # increasing count
            count = count + 1

# printing final answer
print("Total values greater than one million:", count)