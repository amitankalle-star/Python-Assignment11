num = int(input("Input: "))

if num > 1:
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            print("Output: Not a Prime Number")
            break
    else:
        print("Output: Prime Number")
else:
    print("Output: Not a Prime Number")


# Output:

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 11>python Q1-PrimeNumber.py
# Input: 11
# Output: Prime Number

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 11>python Q1-PrimeNumber.py
# Input: 10
# Output: Not a Prime Number