

#6. Count the frequency of every character in a string banana
def count_characters():
    string = "banana"
    frequency ={}
    for char in string:
        if char in frequency:
            frequency[char] += 1
        else:
            frequency[char] =1
    print("Character frequency in the string'banana' is:", frequency)
count_characters()

#7. Given a list of numbers, return only the even numbers without changing their order. Input: [12, 7, 4, 9, 2, 15, 8]
input_list = [12, 7, 4, 9, 2, 15, 8]
even_numbers = [num for num in input_list if num % 2 == 0]
result = even_numbers
print("Even numbers from the list are:", result)

#8. Write a function that determines whether a number is prime.
def prime_number():
    num = int(input("Enter a number to check if it is prime: "))
    if num <= 1 :
        return False
    for i in range(2,num):
        if num % i == 0:
            return False
    else:
        return True
print(prime_number())

#9. greeting
def greet(name):
    return f"Hello {name}"
message = greet("Abhijeeth")
print(message,"!")
#10. print if a number is even or odd
def number():
    input_number = int(input("Enter a number to check if it is even or odd: "))
    if input_number % 2 == 0:
        return "even"
    else:
        return "odd"
print(number())
# 11. Calculate the bill
def totall_bill(price, quantity):
    calculate_price = price * quantity
    return calculate_price
total = totall_bill(100, 5)
print ("Bill : ", total)
#Exercise: Create a function called calculate that accepts two numbers and an operator.
def calculate(num1,num2,operator):
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        return num1 / num2
print(calculate(6,3,"/"))
print(calculate(6,3,"*"))
print(calculate(6,3,"+"))
print(calculate(6,3,"-"))
#Exercise: Salary calculator
def calculate_salary(basic,hda,rda):
    total_salary = basic + hda + rda
    return total_salary
result = calculate_salary(35000, 3000, 1000)
print("Total Salary:", result)
#Exercise : Password validation
def validate_password(password):
    if len(password) < 8:
        return "Password must contain at least 8 characters."
    elif not any (char.isupper() for char in password) or not any(char.islower() for char in password):
        return "Password must contain both uppercase and lowercase letters."
    elif not any(char.isdigit() for char in password):
        return "Password must contain at least one digit."
    elif not any(not char.isalnum() for char in password):
        return "Password must contain at least one special character."
    else:
        return "Password is valid."
password = input("Enter a password to validate: ")
print(validate_password(password))
