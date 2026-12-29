"""
write a program to input a number and check whether its a multiple of 7 or not
"""

n = int(input())
if n % 7 == 0 and n % 13 == 0:
    print("The number is multiple of 7")
else:
    print("The number is not multiple of 7")
