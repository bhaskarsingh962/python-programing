import math;


#find square
# num = int(input("Enter a number : "))
# def squre(num):
#     result = num * num
#     print(result)

# squre(num)


# take two number as input
# num1 = int(input("Enter a number1 : "))
# num2 = int(input("Enter a number2 : "))
# def sum(num1, num2):
#     return num1 + num2

# ans = sum(num1, num2)
# print(ans)



# function parameter

# num = int(input("Enter a radius : "))

# def find(num):
#     area = math.pi * num * num
#     circumference = 2 * math.pi * num
#     return round(area, 3), round(circumference, 3)

# area,circumference = find(num)
# print(f"Area is : {area} and circumfrence is : {circumference}")




# finction for greet
# def greet(name="bhaskar"):
#     print(f"welcome! {name}")   

# greet("bhaskar")       



# this is lambda function
# cube = lambda x: x**3
# print(cube(4))



# varible length argument
# when you dont know the length of variable 
# def sum_all(*args):
#    return sum(args)

# print(sum_all(1,2,3))
# print(sum_all(1,2))
# print(sum_all(1,2,3,5,6,6))


# when you want to pass multiple value 
# def fun_kwargs(**kwargs):
#     for key, value in kwargs.items():
#         print(f"{key} - {value}")

# fun_kwargs(name="bhaskar", age="23")
# fun_kwargs(name="bhaskar")
# fun_kwargs(name="bhaskar", age="23", hobbies="calesthenics")




# how to  use yield
# when you want to print a number in simple form not like a list or somthing in that yield remeber all the values of the numbers 
# def evenGen(limit):
#   for i in range(2, limit+1, 2):
#     yield i
    
# for i in evenGen(10):
#   print(i)




# recursive factorial
num = int(input("enter a number : "))

def fact(num):
  if num<=1:
    return 1
  return num * fact(num-1)

result = fact(num) 
print(result)