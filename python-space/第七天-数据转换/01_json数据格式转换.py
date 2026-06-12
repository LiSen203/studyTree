import json
#准备符合格式json格式要求的python数据
data=[{"name":"老王","age":16},{"name":"张三","age":20}]
#通过json.dumps(data)方法把python数据转化为了json数据
data1 = json.dumps(data,ensure_ascii=False)
#通过json.loads(data)方法把json数据转化为了python数据
data2 = json.loads(data1)
print(data1)
print(data2)


# json：是一种轻量级的数据交互格式，采用完全独于编程语的文本
