# 类：手机（泛指、概念、模板）
# 对象：小米 14（白色）、iPhone15（黑色）、华为 Mate60

# 1. 定义类（模板）
class Phone:
    # 成员变量（属性）
    brand = "手机"
    
    # 成员方法（行为）
    def call(self):
        print("打电话")

# 2. 通过类 创建 对象（实例化）
p1 = Phone()   # 对象1
p2 = Phone()   # 对象2