# 只能有一行表达式，不能写复杂逻辑
# 自动return 表达式结果，不用写 return
# 没有函数名，所以叫匿名函数

def test_func(funcTotail):
  result = funcTotail(1,4)
  print(result)


test_func(lambda x,y:x+y)  #5