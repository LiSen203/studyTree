# 下标索引
s = "hello"
print(s[0])    # h
print(s[1])    # e
print(s[-1])   # o  最后一个
print(s[-2])   # l

# 切片（和列表一模一样）
s = "abcdef"
print(s[1:4])     # bcd
print(s[:3])      # abc
print(s[::2])     # ace  隔一个取一个
print(s[::-1])    # fedcba  反转字符串（超级常用）

#  for 循环
s = "hello"
for ch in s:
    print(ch)   # 逐个输出 h e l l o

# while 循环（下标遍历）
s = "hello"
i = 0
while i < len(s):
    print(s[i])
    i += 1 #如果没有条件将进入死循环

# 字符串常用方法
# 1. 长度 len ()
print(len("hello"))  # 5

# 2、查找子串 index /find
s = "hello"
print(s.find("e"))   # 1  返回下标，找不到返回 -1
print(s.index("l"))  # 2  找不到报错

#  3、统计次数 count
print(s.count("l"))  # 2

#4、替换 replace（生成新字符串）
s = "hello"
s2 = s.replace("l", "x")
print(s2)   # hexxo

#5、大小写
s.upper()    # HELLO
s.lower()    # hello


#6 去除两边空白 strip
s = "  hello  "
print(s.strip())  # hello

# 7、分割 split
s = "a,b,c"
print(s.split(","))  # ['a','b','c']  变成列表

#8、拼接 join
lst = ['a','b','c']
print("-".join(lst)) # a-b-c