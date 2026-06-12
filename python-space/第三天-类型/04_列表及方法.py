
 # 列表下标  也是与js一样 从0开始依次递增  从右到左依次是-1 -2 -3  一定不要超出范围

 #列表的常用方法 包含基本的下标索引取值 还有插入 删除 清空 修改 统计元素个数

lst = [10, 20, 30, 40, 50]
# 正向索引（从0开始）
print(lst[0])   # 10
print(lst[2])   # 30
   
# 反向索引（-1最后一个）
print(lst[-1])  # 50
print(lst[-2])  # 40
   
# 切片 [起始:结束:步长]
print(lst[1:4])   # [20,30,40]
print(lst[:3])    # [10,20,30]
print(lst[::2])   # [10,30,50]  偶数索引  所以得到[10,30,50]
print(lst[1::2])   # [20,40] 奇数索引 

# #########################################################
# 方法#

# 添加元素
lst.append(60)   # [10,20,30,40,50,60]
lst.insert(2, 99)  # 在下标2插入99
lst.extend([70,80])  # 把另一个列表加进来

# 删除元素
del lst[2]       # 删除下标2 
x = lst.pop(1)   # 删除下标1，返回被删元素
lst.pop()        # 无参：删除最后一个
lst.remove(30)    # 删除值为30的元素
lst.clear()      # 变成空列表 []

# 统计与查询
print(len(lst))   # 列表长度

Newlst = [1,2,2,3,2]  #某个值出现次数：count ()
print(Newlst.count(2))  # 3

# 查找元素下标：index ()
print(Newlst.index(2))  # 1（第一个2的位置）

#排序、反转

lst.sort()        # 升序排序
lst.sort(reverse=True) # 降序
lst.reverse()     # 反转列表

########################################
# 总结#

# 索引取值正负数，切片冒号分三段
# 修改直接用下标
# 添加 append insert extend
# 删除 del pop remove clear
# 长度 len，次数 count，位置 index
# 排序 sort，反转 reverse