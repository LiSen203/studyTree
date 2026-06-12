# 程序运行出错，中断崩溃，就是异常。
# print(10 / 0)  # ZeroDivisionError
# print(abc)     # NameError
# [1,2][100]    # IndexError


#捕获异常 try:   except:
try:
    print(10 / 0)
except:
    print("出错了！")
    
#捕获多个异常
# try:
#     # code
# except (ZeroDivisionError, IndexError, NameError):
#     print("出现了数字/索引/名称错误")


#获取所有异常信息

try:
    10 / 0
except Exception as e:
    print("异常信息：", e)
    
    
    

# 总结：
# try 放危险代码，except 捕获错误，else 没错误执行，finally 一定执行


    
    
    