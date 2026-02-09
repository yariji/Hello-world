'''#day2
x = 5
y = 10
print(x+y)
print(x-y)
print(x>y)
print(x<y)
print(x==y)#both sides are equal
print(x!=y)#does not equal to
'''
'''#logical operators
age = 20
has_id = False
print(age>=18 and has_id) #both conditions must be true
print(age<=18 or has_id) #at least one condition must be true   
print(not has_id)
'''
'''#example
email = input("enter your email : ")
password = input("enter your password : ")
if email == "admin@gmail.com" and password == "1234":
    print("Login successful")
else:
    print("Invalid email or password")'''
'''#example 2 
#ask two numbers from user and do calculations
num1 = float(input("enter first number"))
num2 = float(input("enter second number"))

print("sum:",num1+num2)
print("difference:",num1-num2)
print("product:",num1*num2)
print("quotient:",num1/num2)'''
#example 3
'''age = int(input("enter your age: "))
if age>=18:
    print("you can register here")
else:
    print("Not allowed to register")'''
'''#example 4 smart login system
correct_email = "user@gmail.com"
correct_password = "pass123"
attempts = 3

while attempts >0:
    email = input("enter your email :  ")
    password = input("enter your password : ")
    if email == correct_email and password == correct_password:
        print ("login successful")
        break
    else:
        attempts -= 1
        print("invalid email or password. Attempts left:", attempts)
if attempts == 0:
    print("account locked due to too many failed attempts")'''
'''#mini shop
price = 1000

qty = int(input("enter quantity : "))
total_cost = price * qty
if qty >= 10:
    discount = total_cost * 0.20
elif qty >= 5:
    discount = total_cost * 0.10
else:
    discount = 0
final = total_cost - discount

print ("total price:",'Rs', total_cost)
print("discount:",'Rs',discount)
print("final price:",'Rs', final)'''
'''#password validator
username = input("enter username: ")
password = input("enter password: ")

if len(password)<6:
    print("password must be at least 6 characters long")

elif password == username:
    print("password cannot be same as username")

elif "123" not in password:
    print("password must contain 123")
else:
    print("Strong password")'''

'''score = 0
q1 = input("what is the capital of Nepal? ")
if q1.lower()=="kathmandu":
    score += 1
q2 = input("5 + 3 = ")
if q2 == "8":
    score += 1
q3 = input("Python is a language? (yes/no)")
if q3.lower() == "yes":
    score +=1
print("your score is", score, "out of 3")

if score == 3:
    print("Excellent! You got all questions correct.")
elif score == 2:
    print("Good job")
else:
    print("Need more improvement")'''

'''balance = 5000

print('Welcome to the ATM')
print("1. check balance")
print("2. withdraw")
print("3. deposit")

choice = input("Choose an option:")
if choice == '1':
    print("your remaining balance is:",balance)
elif choice == '2':
    amount = float(input("enter amount to withdraw:"))
    if amount > balance:
        print("insufficient balance")
    elif amount > 2000:
        print("max withdraw limit is 2000")
    else:
        balance = balance -  amount
        print("withdraw successful. remaining balance is:", balance)
elif choice == '3':
    amount = float(input("enter amount to deposit:"))
    balance = balance + amount
    print("deposit successful. current balance is:", balance)

else:
    print ("invalid option ")'''


