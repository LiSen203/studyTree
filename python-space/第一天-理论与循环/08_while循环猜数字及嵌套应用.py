# 获取随机数
import random

num = random.randint(1, 100)
print(num)
# 用一个变量猜测了多少次
count = 0


# 记录一个布尔类型的变量 做循环是否继续的标记
flag = True
while flag:
    guess_num = int(input("请输入你要猜测的数字"))
    count += 1
    if guess_num == num:
        print("猜中了")
        # 将flage为False 终止循环条件
        flag = False
    else:
        if guess_num > num:
            print(f"你猜的大了（这是你第{count}次猜测）")
        else:
            print(f"你猜的小了（这是你第{count}次猜测）")


print(f"你总共猜测了{count}次")
