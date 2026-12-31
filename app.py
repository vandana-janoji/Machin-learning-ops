# units = int(input("Enter the number of units consumed: "))

# if units <= 200:
#     bill = units * 0.50

# elif units <= 400:
#     bill = (units * 0.65) + 100

# elif units <= 600:
#     bill = (units * 0.80) + 200

# else:
#     bill = (units * 1.25) + 425

# print("Electricity Bill = ₹", bill)






# print("Hello World")

# a = 5
# b = int(input("Enter a number: "))

# print(b)



# ## What is variable ?
# * a variable stores the data in a program.
# * Python does not required type declaration.
# * The type is decided by the value assigned.


# a = 5
# print(type(a))

# name = "vandana"
# print(type(name))

# c = 7.5
# print(type(c))



# x=1
# y=2.5
# z="python"
# x,y,z = 1,2.5,"python"
# print(x,y,z)



# n=int(input("enter a number:"))
# print(n)
# while n!=1:
#     if n%2==0:
#         n=n//2
#         print(n)
#     else:
#         n=3*n+1
#         print(n)






# def add(a,b):
#     return a+b
# sum =add(5,5)
# print(sum)



# def sub(a,b):
#     return a-b
# sum =sub(5,3)
# print(sum)


# def multi(a,b):
#     return a*b
# sum =multi(5,3)
# print(sum)


# def div(a,b):
#     return a/b
# sum =div(10,2)
# print(sum)


# a=[1,2,3,4,5,"hello",2.2,True]
# print(a[1])
# print(a[5])


# a=[1,2,3,4,5,"hello",2.2,True]
# print(a[-3])
# print(a[-1])


# a=[10,20,30,40,50]
# print(a[1:4])


# a=[10,20,30,40,50]
# print(a[2:5])



# a=[10,20,30,40,50]
# a.append(60)
# a.insert(1,40)
# a.remove(30)
# a.pop()
# print(a)


# a=[10,20,30,40,50]
# print(len(a))


from os import name


student={
    "name":"vandana",
    "age":20
}
print(student["name"])
print(student)