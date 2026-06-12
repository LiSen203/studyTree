# 标准格式：key: value
student = {
    "name": "张三",
    "age": 18,
    "gender": "男"
}

d = {}       # 空字典
d = dict()   # 也可以

student = {"name": "张三", "age": 18}

print(student["name"])   # 张三
print(student["age"])    # 18

print(student.get("height"))  # None 不报错
print(student.get("height", 0)) # 不存在返回默认值 0

# 增加 / 修改
student = {"name": "张三"}

# 修改（key 存在就是修改）
student["age"] = 19

# 添加（key 不存在就是添加）
student["gender"] = "男"

print(student)
# {'name': '张三', 'age': 19, 'gender': '男'}

# 删除
student = {"name": "张三", "age": 18}

# 1. del 删除
del student["age"]

# 2. pop 删除并返回值
student.pop("name")

# 3. 清空
student.clear()

# 字典常用方法
d = {"a": 1, "b": 2}

# 所有 key
print(d.keys())    # dict_keys(['a', 'b'])

# 所有 value
print(d.values())  # dict_values([1, 2])

# 所有 (key, value)
print(d.items())   # dict_items([('a', 1), ('b', 2)])

#循环 key

for key in d:
    print(key, d[key])

# 循环 key + value
for key, value in d.items():
    print(key, value)  