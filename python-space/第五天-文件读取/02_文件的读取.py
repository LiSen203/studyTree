# 打开文件
# 3 种读方法
# f.read() → 一次性读完所有内容
# f.readline() → 读一行
# f.readlines() → 全部读成列表，每行一个元素

f=open("D:/studyPython/python-space/第五天/你好.txt","r",encoding="utf-8")
# print(f"read方法读取全部内容的结果是：{f.read()}")
# print(f"read方法读取全部内容的结果是：{f.readline()}")
# print(f"read方法读取全部内容的结果是：{f.readlines()}")

# \n是换行符
# \t是制表符,对齐


# for循环读取文件
for line in f:
  print(f"每一行{line}")
  
# 文件的关闭  如果不关闭则会一直提示文件占用
f.close()

#with open语法  with语法可以自动关闭文件
with open("D:/studyPython/python-space/第五天/你好.txt","r",encoding="utf-8") as f:
  print(f.read())

