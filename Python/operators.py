a=9
b=2
print("Addition:",a+b)
print("Subtraction:",a-b)
print("Multiplication:",a*b)
print("Division:",a/b)
print("Floor Division:",a//b) #gives the quotient without the decimal part
print("Modulus:",a%b) #gives the remainder
print("Exponentiation:",a**b) #for power

#assignment operators
num=10
num+=5 #num=num+5
print(num)
num-=3 #num=num-3
print(num)
num*=2 #num=num*2
print(num)
num/=4 #num=num/4
print(num)
num%=5 #num=num%5
print(num)
num**=3 #num=num**3
print(num)
num//=2 #num=num//2
print(num)

#comparison operators
a=5
b=10
print("Equal:",a==b)
print("Not Equal:",a!=b)
print("Greater Than:",a>b)
print("Less Than:",a<b)
print("Greater Than or Equal:",a>=b)
print("Less Than or Equal:",a<=b)

#logical operators
a=True
b=False
c=True
print("Logical AND:", a and b and c)
print("Logical OR:", a or b or c)
print("Logical NOT:", not c)

#identity operators
x=[1,2,3]
y=x
z=[1,2,3]
print("x is y:", x is y) #True, because x and y refer to the same object
print("x is z:", x is z) #False, because x and z refer to different objects
print("x is not z:", x is not z) #True, because x and z refer to different objects