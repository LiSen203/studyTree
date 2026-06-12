# 子类写一个和父类一模一样的属性名 → 直接覆盖父类属性

class Fu:
    name = "父类名字"

class Zi(Fu):
    # 复写/覆盖父类属性
    name = "子类名字"

z = Zi()
print(z.name)  #子类名字

# 父类有属性，子类自己写 __init__，会直接覆盖掉父类的构造和属性
class Fu:
    def __init__(self):
        self.age = 18

class Zi(Fu):
    # 子类重写构造方法
    def __init__(self):
        self.age = 25  # 覆盖父类age

z = Zi()
print(z.age)  # 25

#私有属性 覆盖不了  父类 __私有属性  子类无法继承、无法复写、无法覆盖
# 两个完全独立，互不影响，不算覆盖
class Fu:
    __money = 100

class Zi(Fu):
    __money = 999  

# ------------------------------------------------------------


# 方式一：super () 调用
class Fu:
    def show(self):
        print("父类方法")

class Zi(Fu):
    def show(self):
        # 1. super() 调用父类方法
        super().show()


# 父类名.(self) 调用（类名直接访问）
class Zi(Fu):
    def show(self):
        # 2. 父类名.方法(self)
        Fu.show(self)