# 最常用的五个核心魔术方法

# ① 构造方法
def __init__(self):

#  ② 析构方法   
def __del__(self):

# ③ 字符串输出方法
def __str__(self):

# ④ repr 方法
def __repr__(self):
    
# ⑤ 长度魔术方法
def __len__(self):



class Person:
    # 构造：创建对象自动跑
    def __init__(self, name):
        self.name = name
        print("__init__ 执行")

    # 字符串打印
    def __str__(self):
        return f"人物：{self.name}"

    # 析构：对象销毁自动跑
    def __del__(self):
        print("__del__ 执行，对象销毁")

p = Person("小明")
print(p)   # 自动调用 __str__