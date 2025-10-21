#Q1
# def greet():
#     username = "Yossi Shapira"
#     return f"Hello, {username}!"
# print(greet())

#Q2
# counts = {"a":1, "b":2, "c":3}
# a = list(counts.keys())
# for k in a:
#     if counts[k] % 2 == 1:
#         del counts[k]    
# print(counts)

#Q3
# text = "debugging"
# print(text + "!")

#Q4
# nums = [1, 2, 3]
# for i in range(0, len(nums) - 1):
#     print(nums[i + 1])


#Q5
# config = {"host": "localhost", "port": 5432, "username": "Shmuel"}
# print(config["username"])


#Q6
# age = "12"
# print(int(age) + 5)


#Q7
# user_input = "12.5"
# print(int(user_input))


#Q8
# def ratio(a, b):
#     if b == 0:
#         return 
#     return a / b
# print(ratio(10, 0))

#Q9
# import json
# print(json.dumps({"ok": True}))


#Q10
# def down(n):
#     if n <= 0:
#         return 0
#     print(n)
#     return down(n - 1)

# print(down(6))



# def down(n):
#     return down(n - 1)
# print(down(5))


#Q11
# x = 5
# while x > 0:
#     print(x)
# x never changes


