"""
GIT Practice File: Tribonacci Method Comaprison
By: Maria-Bytes
11/05/2025
"""

#my Goal is to compare the length of the tribonacci defined method, one that does not use memorization, to a method that does use memorziation.

#Recursive Method
def tribonacci(n):
        if n == 0:
            return 0
        elif n == 1:
            return 0
        elif n == 2:
            return 1
        else:
            return tribonacci(n-1) + tribonacci(n-2) + tribonacci(n-3)

#Memorization     
def memorization(n, m=None): # m in this case is the memorized list
    if m is None:
          m = {}  #mutable list to store numbers
    if n in m:
        return m[n]
    
    #runs through the tribonacci but with memorization
    if n == 0:
        m[n] = 0
    elif n == 1:
        m[n] = 0
    elif n == 2:
        m[n] = 1
    else:
        m[n] = memorization(n-1, m) + memorization(n-2, m) + memorization(n-3, m)  

    return m[n] 




# Testing Examples
if __name__ == "__main__":
    examples = [
        (0, 0),  # T(0) = 0
        (1, 0),  # T(1) = 0
        (2, 1),  # T(2) = 1
        (3, 1),  # T(3) = T(2) + T(1) + T(0) = 1 + 0 + 0 = 1
        (4, 2),  # T(4) = T(3) + T(2) + T(1) = 1 + 1 + 0 = 2
        (5, 4),  # T(5) = T(4) + T(3) + T(2) = 2 + 1 + 1 = 4
        (6, 7),  # T(6) = T(5) + T(4) + T(3) = 4 + 2 + 1 = 7
        (7, 13), # T(7) = T(6) + T(5) + T(4) = 7 + 4 + 2 = 13
        (8, 24), # T(8) = T(7) + T(6) + T(5) = 13 + 7 + 4 = 24
        (9, 44), # T(9) = T(8) + T(7) + T(6) = 24 + 13 + 7 = 44
        (10, 81), # T(10)=T(9)+T(8)+T(7)=44+24+13=81
        (20, 35890), # T(20)=T(19)+T(18)+T(17)=19513+10946+5768=35890
        (25, 755476), # T(25)=T(24)+T(23)+T(22)=410,744 + 223,317 + 121,415 = 755,476
        (27, 2555757), # T(27)=2555757 
    ]

import time #importing time for the timer

#prints the restults in terminal
print("-----------------Testing Tribonacci-----------------")
for n, expected in examples:
    start_time = time.time()
    result: int = tribonacci(n)
    end_time = time.time()
    print(f"tribonacci({n}) = {result} (Time: {(end_time - start_time)*1000:.6f} milliseconds)")
print("tribonacci(n) Testing complete!\n")

print("-----------------Testing Tribonacci with Memorization-----------------")
for n, expected in examples:
    start_time = time.time()
    result: int = memorization(n)
    end_time = time.time()
    print(f"tribonacci({n}) = {result} (Time: {(end_time - start_time)*1000:.6f} milliseconds)")
print("tribonacci(n) with Memorization Testing complete!\n")
