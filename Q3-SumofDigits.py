num = int(input("Enter a number: "))

total = 0
temp = abs(num)

while temp > 0:
    digit = temp % 10
    total += digit
    temp //= 10

print("Sum of digits:", total)

# Output:

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 11>python Q3-SumofDigits.py
# Enter a number: 123
# Sum of digits: 6

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 11>python Q3-SumofDigits.py
# Enter a number: 4563
# Sum of digits: 18