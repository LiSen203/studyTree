# 1--位置参数
#按顺序传参，实参和形参位置一一对应，不能乱序。
def info(name, age):
    print(f"姓名：{name}，年龄：{age}")

# 调用：按顺序传参
info("张三", 20)  # 正确：name=张三，age=20
# info(20, "张三")  # 错误：顺序颠倒


# 关键字传参
def info(name, age):
    print(f"姓名：{name}，年龄：{age}")

# 关键字传参：不看顺序，只看名字
info(age=25, name="李四")  # 正确


#3. 默认参数(缺省传参)---定义函数时给参数赋默认值，调用时不传该参数就用默认值。
# age 设置默认值 18
def info(name, age=18):
    print(f"姓名：{name}，年龄：{age}")

info("王五")        # 不传 age → 使用默认值 18
info("赵六", 30)    # 传参 → 覆盖默认值

#不定长位置传递参数 *args
#接收任意多个位置参数，打包成元组（tuple），适合参数数量不确定的场景。
# *args 接收所有多余的位置参数
def add(*args):
    total = sum(args)
    print(f"传入的数字：{args}，总和：{total}")

add(1, 2)          # 2个参数
add(10, 20, 30)    # 3个参数
add(5, 6, 7, 8)    # 4个参数

#关键字不定长传递参数 **kwargs
#接收任意多个关键字参数，打包成字典（dict）。
# **kwargs 接收所有多余的关键字参数
def user_info(**kwargs):
    print("用户信息：", kwargs)

user_info(name="小明", age=18, city="北京")#{'name': '小明', 'age': 18, 'city': '北京'}
user_info(name="小红", gender="女")  # {'name': '小红', 'gender': '女'}

