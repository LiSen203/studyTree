# 类中定义的属性（变量），我们称之为：成员变量
# 类中定义的为（函数），我们称之为：成员方法
# 定义一个类
class Person:
    # 成员变量（属性）：描述特征
    name = "小明"
    age = 18

    # 成员方法（函数）：描述行为
    def say_hello(self):
        print("我是", self.name)