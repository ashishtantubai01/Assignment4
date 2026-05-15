"""
Problem 303 - Multiples with Small Digits

For a positive integer n, find the least positive multiple of n
that contains only digits less than or equal to 2.

The program calculates this value for numbers from 1 to 100
and prints the final sum.
"""

from collections import deque

# Function to find the smallest multiple
# using only digits 0, 1 and 2
def find_small_multiple(n):

    # starting numbers
    queue = deque(["1", "2"])

    while queue:

        # take first number from queue
        num = queue.popleft()

        # check if number is divisible by n
        if int(num) % n == 0:
            return int(num)

        # create new possible numbers
        queue.append(num + "0")
        queue.append(num + "1")
        queue.append(num + "2")


# variable to store final sum
total = 0

# checking values from 1 to 100
for n in range(1, 101):

    # find smallest multiple
    value = find_small_multiple(n)

    # add quotient into total sum
    total += value // n

# printing final answer
print("Final Sum:", total)