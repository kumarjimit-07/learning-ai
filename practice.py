'''
#      1 write a program to enter a number and display its hex and octal equivalent and its square root

num = int(input("enter a desirable number "))
print("hexadecimal of " + str(num) + " : " + str(hex(num)))
print("octal nnumber of : " + str(num) + " : " + str(oct(num)))
print("square root of " + str(num) + " : " + str(num**0.5))
'''

#       2 write a program to read and write values of variable different datatypes

#num = int(input("enter a number "))
#amt = float(input("enter a float value "))
#code = str(input("say good morning"))
#print("interger datatype is " + str(num) + "\n", "float datatype is " + str(amt)+ "\n" , "code is " , code + "\n", "all data types are printed")

#       3 write a program to calculate the area of triangle using herone formula 

#a = float(input("enter the first side of triangle "))
#b = float(input("enter the second side of triangle "))
#c = float(input("enter the third side of triangle "))
#s = (a+b+c)/2
#ar = (s*(s-a)(s-b)(s-c))**0.5
#print("area of triangle is " , str(ar))

#       4 write a program to calculate the distance between two points

#X1 = float(input("enter first x coordinate"))
#Y1 = float(input("enter first y coordinate"))
#X2 = float(input("enter second x coordinate"))
#Y2 = float(input("enter second y coordinate")
#Distance = ((X2-X1)**2+(Y2-Y1)**2)**0
#print("distance is " , Distance)

#      5 write a program to run mathematical operation on two number 

#num1 = int(input("enter two numbers:"))
#num2 =int(input("enter two numbers:"))
#add_res =num1+num2
#sub_res =num1-num2
#mul_res = num1*num2
#idiv_res =num1/num2 
#modiv_res = num1%num2
#fdiv_res = float(num1/num2)
#print("result is : " , str(add_res))
#print("result is : " , str(sub_res))
#print("result is : " , str(mul_res))
#print("result is : " , str(idiv_res))
#print("result is : " , str(modiv_res))
#print("result is : " , str(fdiv_res))

#        6 write a program to perform additon , subtaction , division,and multiplication  on two following point numbers 

#num1 = float(input("enter two numbers :"))
#num2 = float(input("enter two numbers :"))
#add_res = num1+num2
#sub_res = num1-num2
#mul_res = num1*num2
#div_res = num1/num2
#print(str(num1)+ " + "+str(num2)+" = "+" %.2f"%add_res)
#print(str(num1)+ " - "+str(num2)+" = "+" %.2f"%sub_res)
#print(str(num1)+ " * "+str(num2)+" = "+" %.2f"%mul_res)
#print(str(num1)+ " / "+str(num2)+" = "+" %.2f"%div_res)

#        7 write a program that demonstrate the use of relational operators

#x = 10
#y = 20
#print(str(x)+" > " +str(y)+ " = " +str(x>y))
#print(str(x)+ " < " +str(y)+ " = " +str(x<y))
#print(str(x)+ " < " +str(y)+ " = " +str(x<y))
#print(str(x)+ " == " +str(y)+ " = " +str(x==y))
#print(str(x)+ " != " +str(y)+ " = " +str(x!=y))
#print(str(x)+ " <= " +str(y)+ " = " +str(x<=y))
#print(str(x)+ " >= " +str(y)+ " = " +str(x>=y))

#       8 write a program to calculate the area of circle

#rad = float(input("enter the value of radius : "))
#print(" area of cirle with radius +" +str(rad)+ " = " ,str(3.14*rad*rad))

#       9 write a program to calculate average of a number and their deviation.

#num1 = float(input("enter the first number : "))
#num2 = float(input("enter the second number : "))
#avg = (num1 + num2)/2
#print(" average of given two number is " +str(avg))
#dev1 = avg - num1
#dev2 = avg - num2
#print("deviation of first number is " +str(dev1))
#print("deviation of second number is " +str(dev2))

#      10  write a program to convert degree fahrenheit into degree celcius

#temp = float(input("temperature to convert : "))
#celcius = 0.56 * (temp - 32)
#print("the converted tempertaure is " +str(celcius))

#      11  write a program to calculate the total amount in piggy bank coin of 10 , 5 , 2 , 1 

#num_of_coins_of_10 = int(input("enter the total number of 10 rupees coins : "))
#num_of_coins_of_5 = int(input("enter the total number of 5 rupees coins : "))
#num_of_coins_of_2 = int(input("enter the total number of 2 rupees coins : "))
#num_of_coins_of_1 = int(input("enter the total number of 1 rupees coins : "))
#print("total number of coins of 10 rupees = " +str(num_of_coins_of_10*10))
#print("total number of coins of 5 rupees = " +str(num_of_coins_of_5*5))
#print("total number of coins of 2 rupees = " +str(num_of_coins_of_2*2))
#print("total number of coins of 1 rupees = " +str(num_of_coins_of_1*1)) 
#print("total amount of coins = " , num_of_coins_of_10*10 + num_of_coins_of_5*5 + num_of_coins_of_2*2 + num_of_coins_of_1*1)

#       12 write a program to print a bill amount for an item given its quantity sold , value , discount , nd tax

#qty = int(input("enter the number of qty sold "))
#val = float(input("enter the value of qty "))
#discount = float(input("enter the discount given "))
#tax = float(input("tax have been paid "))
#amt = qty*val
#dis_amt = (qty * discount)/100
#sub_total = amt - dis_amt
#tax_amt = (sub_total*tax)/100
#total_amt = sub_total + tax_amt
#print("'''''''''bill''''''''''")
#print("quantity sold -- " , qty)
#print("price per item -- " , val)
#print("\n  ..............")
#print("amount\t" , total_amt)
#print("discount\t" , discount)
#print("\n .............")
#print("subtotal\t", sub_total)
#print("tax\t", tax_amt)
#print("\n ....................")
#print("total amount",total_amt)

#    13 write a program using foor loop to calculate the average of first n natural numbers.

#n = int(input("enter the value of n : "))
#s = 0
#avg = 0.0
#for i in range(1,n+1):
#    s = s+1
#avg = s/i
#print("sum of natural number of " ,n ,":",s )
#print("average of natural number of " ,n ,":",avg )

#       14  write a program  to determine whether the person is eligble for vote or not ?

#age = int(input("enter the age of person : "))
#if(age>=18):
#    print("peson is eligble for vote")
#else:(print("user is not eligble"))

#       15  write a program to determine the character entered by the user 

#char = input("enter the character to check : ")
#if(char.isalpha()):
#    print("input is a alphabet ")
#elif(char.isdigit()):
#    print("input is a digit ")
#elif(char.isspace()):
#    print("input is a white space")

#       16  write a program to check whether the person is eligble to vote or not.if he is not eligible display how many years are left to be eligible

#age = int(input("enter the age to check "))
#left_age = 18-age
#if(age>=18):
#    print("user is eligible for vote ")
#else:
#    print("user is  " + str(left_age) + " year age left for eligible")

#       17  write a program to find larger of two number

#a = float(input("enter first number to check : "))
#b = float(input("enter second number to check : "))
#if(a>b):
#    print("a is greater ")
#else:(print("b is greater "))

#       18  write a program to check to enter number is even or odd

#num = int(input("enter number for check even or odd : "))
#if(num%2==0):
#    print("the number user enter"+str(num)+ "is a even number")
#else:(print("input number is a odd number"))

#       19  write a program to enter any character.if the entered character is in lowercase then convert it into uppercase and if it is in uppercase then convert it into lowercase.

#ch = input("enter any character : ")
#if(ch>='A' and ch<='Z'):
#    ch1 = ch.lower()
#    print(ch1)
#else:
#    ch2 = ch.upper()
#    print(ch2)

#       20  program to check the number is positive negative or equal to zero

#num = int(input("enter num to check "))
#if(num>0):
#    print("number is positive")
#elif(num<0):
#    print("number is negative")
#elif(num==0):
#    print("number is equal to zero")

#       21  write a program to check the enter character is vowel or consonant

#ch = str(input("enter character for check: "))
#if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u'):
#    print("the character input is a vowel ")
#elif(ch == 'O' or ch == 'A' or ch == 'I' or ch == 'E' or ch == 'U'):
#    print("the characyer is a vowel ")
#else:
#    print("character is consonant ")

#       22  write a program to check for greater number between three numbers

#num1 = int(input("enter first number "))
#num2 = int(input("enter second number "))
#num3 = int(input("enter third number "))
#if(num1>num2):
#    if(num1>num3):
#        print("num1 is greater ")
#    else:
#        print("num3 is greater ")
#elif(num2>num3):
#    print("num2 is greater ")
#else:
#    print("num3 is greater ")

#       23  write a program that promts the user to enter a number between 1 - 7 and then display the corresponding day of the week.

#num = int(input("enter the number between 1 to  7 "))
#if(num==1):print("sunday")
#elif(num==2):print("monday")
#elif(num==3):print("tuesday")
#elif(num==4):print("wednesday")
#elif(num==5):print("thrusday")
#elif(num==6):print("friday")
#elif(num==7):print("saturday")
#else:print("wrong input")

#       24  write a program to calculate tax given the following condition          [ firstly i wrote or instead of and it throw error and then i change it with 'and' now it running ]

#amt = int(input("input amount to check tax "))
#if(amt<1500):
#    print("no tax have to pay ")
#elif(amt>1500 and amt<3000):
#    print("tax have to paid 10% " + "after tax amount is " ,amt*0.10)
#elif(amt>3000 and amt<5000):
#    print("tax have to paid 20% " + "after tax amount is " ,amt*0.20)
#elif(amt>5000):
#    print("tax have to paid 30% " + "after tax amount is " ,amt*0.30)

#       25  write a program to take input from user and check whether the input is either characte or number.if character determine it is uppercase and lowercase ?

#take_input = input("enter any character or number for check ")
#if(take_input >= "a" and take_input <= "z"):
#    print("input is a character and it is in lowercase ")
#elif(take_input >= 'A' and take_input <= 'Z'):
#    print("input is a character and it is in uppercase ")
#else:print("it is a number ")

#       26  write a program to to calculate the sum and average of first 10 numbers

#s = 0
#i = 0
#while(i<=10):
#    s=s+i
#    i = i+1
#avg = s/10
#print("the sum is ",s)
#print("the sum is ",avg)

#       27  write a program to print 20 horizontal *

#i = 1
#while(i<=20):
#    print("*",end="")
#    i = i+1

#       28  write a program to calculate the sum of number from m to n

#m = int(input("enter the value of m "))
#n = int(input("enter the value of n "))
#s = 0
#while(m<=n):
#    s = s + m
#    m = m + 1
#print("sum is ",s)

#       29  write a program to read the numbers until -1 is encounterd.also count the negative posotive and zeroes by the user       

#negative = positive = zeroes = 0
#print("Enter -1 to exit ")
#while(1):
#    num = int(input("enter any number "))
#    if(num == -1):
#        break
#    if(num > 0):
#        positive = positive + 1
#    elif(num == 0):
#        zeroes = zeroes + 1
#    else:negative = negative + 1
#print("num of +ve is ", positive)
#print("num of -ve is ", negative)
#print("num of 0 is ", zeroes)

#       30  Write a program to read the number until -1 is encountered.Find the average of positive and negative number entered by the user

#negative  = positive = 0
#print("Enter -1 to exit ...")
#avg1 = 0
#s1 = 0
#avg2 = 0
#s2 = 0
#while(1):
#    num = int(input("Enter any +ve and -ve number"))
#    if(num == -1):
#        break
#    if(num > 0):
#        positive = positive + 1
#        s1 = num+1
#        avg1 = s1/positive
#    elif(num < 0):
#        negative = negative + 1
#        s2 = num+1
#        avg2 = s2/negative
#print(" Total number is ", positive)
#print(" Total number is ", negative)
#print("avg is ",avg1)
#print("avg is ",avg2)

#       31  write a program to read a character until a * is encountered.Also count the number of uppercase , lowercase and numbers entered by the users.

#print(" type * to exit : ")
#num_count = 0
#up_count = 0
#low_count = 0
#while(1):
#    ch = input("Enter any character : ")
#    if(ch == '*'):
#        break
#    if(ch >= '0' and ch <= '9'):
#        num_count = num_count + 1
#    elif(ch >= 'a' and ch <= 'z'):
#        low_count = low_count + 1
#    elif(ch >= 'A' and ch <= 'Z'):
#        up_count = up_count + 1
#print("num of numbers ", num_count)
#print("num of lowercase ", low_count)
#print("num of uppercase ", up_count)


                #   write a program to enter a number and then calculate the sum of its digit

#sumofdigit = 0
#num = int(input("enter the number "))
#while(num != 0):
#    temp = num % 10
#    sumofdigit = sumofdigit + temp
#    num = num // 10
#print(" sum of digit " , sumofdigit)

                #       write a program to print reverse of a number 

#num = input("enter a number ")
#rev_num = num[::-1]
#print("rev_num is " , rev_num)


        # 2nd approach

#num = int(input("enter a number for reverse "))
#rev_num = 0
#while(num > 0):
#    digit = num % 10
#    rev_num = (rev_num * 10) + digit
#    num = num // 10
#print(rev_num)

                # write a program to find GCD of a number


                # Method 1: Using Python's Built-in math.gcd() (Recommended) Python comes with a built-in function in the math module that handles GCD efficiently.

#import math
#a = 100
#b = 20 
#result = math.gcd(a , b)
#print("gcd of number " , result)

#def find_gcd(a, b):
#    while b != 0:
#        a,b = b , a % b
#        return 1
#    a = 23
#    b = 46
#    print("gcd is ", find_gcd(a, b))                                                                               have some error

                #       write a program to print the countdown 

#n = int(input("enter the starting on countdown "))
#while(n >= 0):
#    print( n , end = "  ")
#    n = n-1

                #       write a program to print sum of average of n natural number using for loop

#n = int(input("enter the value of n "))
#avg = 0
#s = 0
#for i in range ( 1 , n+1):
#    s = s + i
#avg = s / i
#print(avg)
#print(s)


                #       write a program to print the table 

#n = int(input("enter the value of n "))
#for i in range(1 , 11):
#    print( n , " x " , i , " = " , n * i)

                #       write a program to using for loop to print all the numbers from m to n thereby classifying them as odd or even

#m = int(input("enter the value of m "))
#n = int(input("enter the value of n "))  
#for i in range(m,n+1):
#    if(i%2 == 0):
#        print(i,"an even number")
#    else:
#        print(i,"an odd number")

                #       write a program using for loop to calculate factorial of n number.

#num = int(input("enter the number for finding factorial number : "))
#if(num==0):
#    fact = 1
#fact = 1
#for i in range(1,num+1):
#    fact = fact*i
#print("factorial of " , num , "is" , fact)

                #       write a program to print the following pattern pass 1 1 2 3 4 5 pass 2 1 2 3 4 5 pass 3 1 2 3 4 5 pass 4 1 2 3 4 5 pass 5 1 2 3 4 5

#for i in range(1 , 6):
#    print("pass" , i , " - ",end=" ")
#    for j in range(1,6):
#        print(j,end=" ")
#        print()

                #       write a  program to print the following pattern *****

#for i in range(5):
#    print()
#    for j in range(5):
#        print("*" , end='')                

                #       write a program to print the pattern
                #*
                #**
                #***
                #****
                #*****

#for i in range(1 , 6):
#    print()
#    for j in range(i):
#        print("*", end=' ')

                #       wap to print the following pattern 
                #       1
                #       12
                #       123
                #       1234
                #       12345

#for i in range(1 , 6):
#    print()
#    for j in range(1, i+1):
#        print(j , end = '')

                #       write a program to print the following pattern 
                #1
                #22
                #333
                #4444
                #55555

# for i in range(1,6):
#     print()
#     for j in range(1,i+1):
#         print(i,end='')         

                                        ###STRING ###

        #Create a string variable name with your full name. Print:
        #The first character
        #The last character
        #The length of the string

#name = "jimit kumar"
#print(name[0])
#print(name[10])
#print(len(name))

                #       Concatenate two strings: "Hello" and "World" with a space in between.

#print("hello"+" "+"world")

#a = "hello"
#b = "world"
#print(a+" "+b)

                #       Given text = "Python Programming", do the following:
                #       Print the first 6 characters
                #       Print the last 6 characters
                #       Print every second character from the string
                #       Reverse the string text using slicing.

#text = "Python Programming" 
#print(text[0:6])
#print(text[-6:])           
#print(text[::2])    
#print(text[::-1])

                #       Take the string "  i love python programming  " and:
                #       Remove extra spaces from both ends
                #       Convert it to title case
                #       Count how many times "o" appears

#string = "  i  love  python  programming  "
#print(string.strip())
#print(string.title())
#print(string.count("o"))

                #       Check if the string "123abc" is alphanumeric.

#string = "123abc"
#print(string.isalnum())

                #       Using format(), create a sentence:
                #       "My name is John and I am 25 years old."
                #       by passing "John" and 25 as variables.
                #       Do the same using f-strings.
#name = "john"
#age = "25"
#print("my name is {} and i am {} years old".format(name,age))
#print(f"my name is {name} and i am {age} years old")

                #       Given sentence = "Coding in Python is fun", replace "fun" with "awesome" and print it.
                #       Find the index of the word "Python" in sentence.
                #       Convert the entire sentence to uppercase and print it.

#sent = "coding in python is fun "
#New_sent = sent.replace("fun","awesome")
#print(sent.replace("fun", "awesome"))
#print(sent.upper())
#print(sent.index("python"))
#print(New_sent)

                #       Write a program that counts how many vowels are in a given string.

#str = "coding in pthon is fun "
#sum = 0
#vowels = ['a','e','i','o','u']
#for char in str.lower():
#    if(char in vowels):
#        sum+=1
#        print(sum)

                #               #### FUNCTION ###
                
                #       Write a function greet() that prints "Hello, Python Learner!" when called.                
#def greet():
#    print("Hello , Python Learner ! ")
#greet()                

                #       Write a function square(num) that returns the square of a given number. Test it with different numbers.

#def square(num):
#    sqr = num*num
#    return sqr
#print(square(4))

                #       Write a function full_name(first, last) that takes first name and last name as parameters and returns a single string in the format "First Last".

#def full_name(first,last):
#        #new_name = str(first + last)
#        return f"{first} {last}"
#print(full_name("jimit" , "kumar"))

                #       Write a function calculate_area(length, width=10) that returns the area of a rectangle. Test it by calling the function with:
                #Both length and width
                #Only length (use default width)
#def area(length , width):
#    area = length * width
#    return area
#print(area(2 , 4))
#
#def area(length , width = 10):
#    area = length * width
#    return area
#print(area(2))

                #       Write a lambda function that adds two numbers and test it.