#Print your name.
print("gravy")
#Print your name, age, and city on separate lines.
print("my name is gravy\ni am 18 years old\ni am from fatehgarh pam" \
"njtoor")
#Store your name in a variable and print:
name="gravy"
print(name)
#Store two numbers and print their sum.
a=7
b=9
sum=a+b
print("sum:", sum)
#Swap two numbers without using a third variable.
a=7
b=9
print("Before swapping: a =", a, "b =", b)
a=a+b
b=a-b
a=a-b
print("After swapping: a =", a, "b =", b)
#wap to check if the number entered by user is even or odd.
num = int (input("enter a number:"))
if num%2==0:
    print("the number is even")
else:
    print("the number is odd")

    #wap to find the largest number from the three
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    c=int(input("enter third number:"))
    if a>=b and a>=c:
        print("the largest number is:", a)
    elif b>=a and b>=c:
        print("the largest number is:", b)
    else:
        print("the largest number is:", c)

#wap to find a number which is divisible by 7 or not
x=int(input("enter a number"))
if (x%7==0):
    print("the number is divisible by 7")
else:
    print("not divisible by 7")
    

