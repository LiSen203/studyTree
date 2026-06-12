# 函数：是组织好的，可以重复使用的  可以传参  返回值
# 小案列
# 内置函数 len() 完成字符串长度的计算
str1 = 'dsadas'
str2="jianya"
str3='dsadsadasdasdsad'

def strFunc(data):
    count=0
    for i in data:
      count+=1
    print(f"字符串{data}的长度是{count}")
  
strFunc(str1)
strFunc(str2)
strFunc(str3)