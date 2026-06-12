# continue关键字用于：中断本次循环，直接进入下一次循环
# continue可以用于：
# for循环和while循环，效果一致

#continue：跳过这一次，循环继续
#break：循环直接断掉，结束

for i in range(5):
    if i == 2:
        continue
    print(i) #0 1 3 4

for i in range(5):
    if i == 2:
        break  # 直接结束整个循环
    print(i) #0 1      >>到 2 时，整个循环立刻停止，后面 3、4 都不执行了！