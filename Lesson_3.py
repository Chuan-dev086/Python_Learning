password = ""

login_success = False

for i in range(3):
    password = input("Please type the password:")

    if password == "123456":
        print("Correct Password, Login Successful")
        login_success = True
        break

else:
    print("Incorrect Password")

if not login_success:
    print("The account has been locked")

"""
# the other code 

password = ""

# 只要 password 不等于 "123456"，就一直循环
while password != "123456":
    password = input("请输入密码：")
    if password != "123456":
        print("密码错误，请重试！")

print("密码正确，登录成功！")
"""
