num = int(input("Enter number: "))
sum = 0

while num > 0:
    digit = num % 10
    sum += digit
    num //= 10

print("Sum of digits:", sum)


nums = int(input("Enter number : "))
rev = 0 

while nums > 0 :
    digit = nums % 10 
    rev = rev * 10 + digit
    nums //= 10 

    print("Reverse of number is : " , rev)