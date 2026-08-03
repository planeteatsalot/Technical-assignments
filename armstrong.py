# Armstrong number is a number that is equal to the sum of its own digits raised to the power of the number of digits. 

number = int(input("Enter a number: ")) #number input
temp = number #copying number to temp variable
length = len(str(number)) #length of number
sum = 0 #initializing sum

while temp > 0: #confirming that number is positive integer
    digit = temp % 10 #extracting last digit
    sum += digit ** length #adding the digit raised to the power of the length to the sum
    temp //= 10 #removing the last digit again

if sum == number: 
    print("It is an Armstrong number")
else:
    print("It is not an Armstrong number")