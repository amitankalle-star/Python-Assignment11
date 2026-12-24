num = int(input("Enter a number: "))
reverse_num = 0

while num > 0:
    digit = num % 10
    reverse_num = reverse_num * 10 + digit
    num = num // 10

print("Reversed number:", reverse_num)

# Output:

# C:\Users\amita\OneDrive\Desktop\Python Assignments\Assignment 11>python Q4-ReverseNumber.py
# Enter a number: 123
# Reversed number: 321