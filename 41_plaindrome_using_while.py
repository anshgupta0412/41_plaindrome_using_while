num = int(input("Enter a number: "))

original_num = num
reverse = 0

while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num = num // 10

if reverse == original_num:
    print("The number is a palindrome.")
else:
    print("The number is not a palindrome.")
