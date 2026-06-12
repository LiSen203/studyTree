# range(num1,num2) 获取从num1开始到num2结束的数字序列，不含num2本身
range(5, 10)  # 5 6 7 8 9

for x in range(10):
    print(x)  # 0-9


for n in range(7, 10):
    print(n)  # 7 8 9


for n in range(3, 10, 2):  # 第三个参数意思为间隔是2
    print(n)  # 3 5 7 9
