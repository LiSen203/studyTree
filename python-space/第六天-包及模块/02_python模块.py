# 大白话：模块就是一个Python文件，里面有类、函数、变量等，我们可以拿过来用（导入模块去使用）

# 语法
# import 模块名
# import 模块名1，模块名2

# time  py内置时间模块
import time
print('nihao')
time.sleep(2)
print('nihao1212')

# from 模块名 import 功能名

from time import sleep

from time import *  # 这个*表示全部的意思
print("你好")
sleep(5)
print("我好")

# 使用as给特定功能加上别名
# 以下都可以
import time as tt
from time import sleep as yay
tt.sleep(2)
yay.sleep(3)

