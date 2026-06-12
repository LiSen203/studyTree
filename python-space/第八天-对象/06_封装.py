# 封装：将类的属性（成员变量）和行为（成员方法）捆绑，并且提供权限控制，隐藏内部私有细节，只对外暴露安全的访问方式。
# 公有：正常写 name，外面能随便改
# 私有：前面加单个下划线 / 双下划线
# 真正私有：双下划线 __变量、__方法

class Person:
    # 公有成员变量
    name = "张三"
    # 私有成员变量（外部不能直接访问）
    __age = 18

    # 公有方法
    def show(self):
        print("公有方法")

    # 私有方法
    def __secret(self):
        print("私有内容")

 # -------------------

class Person1:
    def __init__(self):
        self.__age1 = 18

    # 公有方法：间接获取私有数据
    def get_age(self):
        return self.__age1

p = Person1()
print(p.get_age())  # 间接拿到私有属性


