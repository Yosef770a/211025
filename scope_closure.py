#q1
# x = 10
# def show():
#     global x
#     x = 5
#     print("Inside:", x)
# show()
# print("Outside:", x)


#q2
# count = 0

# def add():
#     global count
#     count += 1
#     print(count)

# add()


#q3
# msg = "Hi"
# def outer():
#     msg = "Hello"
#     def inner():
#         print(msg)
#     inner()
# outer()


#q4
# def counter():
#     num = 0
#     def add_one():
#         nonlocal num
#         num += 1
#         print(num)
#     add_one()
# counter()


#q5
# name = "Tom"

# def greet():
#     global name
#     name = "Ben"
#     print("Hi", name)

# greet()
# print("Bye", name)


#aq1
# def make_greeter(name):
#     def greet():
#         print("Hi", name)
#     return greet

# say_hi = make_greeter("Dudu")
# say_hi()


