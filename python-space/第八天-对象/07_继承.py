# 父类
class Animal:
    def eat(self):
        print("吃东西")

# 子类 继承 父类
class Dog(Animal):
    pass

# 创建子类对象
d = Dog()
d.eat()  # 直接用父类的方法

# 总结：
# 单继承：儿子直接用爸爸

# 多继承：写在后面的父类优先级更高

# 同名属性 / 方法：后覆盖前