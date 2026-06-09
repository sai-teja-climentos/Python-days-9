# Functions in Python

# A function is a reusable block of code that performs a specific task. Instead of writing the same code multiple times, you can place it inside a function and call it whenever needed.

# Functions help make programs:

# Modular – break large programs into smaller parts.
# Reusable – write once, use many times.
# Readable – code becomes easier to understand and maintain.

# def function_name():
#     print("function is working")

# function_name()


# def greet():
#     print("Hello,World..!")

# greet()    

# Function with Parameters

# Parameters allow you to pass values to a function.

# def greet(name):
#     print("Hello,",name)

# greet("Ram")

# Function with Return Value

# A function can return a result using the return keyword.


# def add(a,b):
#    return a+b

# res = add(10,20)
# print(res)

# def greet(name):
#     print("Hello,",name)

# greet("Tom")
# greet("Tom1")
# greet("Tom2")
# greet("Tom3")
# greet("Tom4")
# greet("Tom5")
# greet("Tom6")
# greet("Tom7")


# Difference Between print() and return
# def show():
#     print("Hello print")
# def send():
#     return "Hello return"  

# x = show()
# Y = send()

# print(x)
# print(Y)

# Default Arguments

# Default values are used if no argument is provided.

# def greet(name="Guest"):
#     print("Welcome",name)


# greet()
# greet("Ram")

# Keyword Arguments

# Arguments can be passed using parameter names.
# def student(name, age):
#     print(name,age)

# student(age=21,name="Ram") 

# Arbitrary Arguments (*args)

# Used when the number of arguments is unknown.

# Arbitrary Arguments (*args)

# Used when the number of arguments is unknown.

# def total(*num):
#     print(sum(num))


# total(10,20,30,40,50)

# Arbitrary Keyword Arguments (**kwargs)

# Used to pass multiple named arguments.

# def details(**data):
#     print(data)


# details(name="ram",age="21",city="Bangalore")

# Local Variables

# Variables created inside a function are local.

# def test():
#     x=100
#     print(x)


# test()

# Global Variables

# Variables declared outside functions are global.

# x=100

# def test():
#     print(x)


# test()

# count = 0

# def increment():
#     global count
     
#     count += 1

# increment()
# print(count)   






