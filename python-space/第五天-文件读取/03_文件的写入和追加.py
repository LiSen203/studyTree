
# w → 只写，清空原有内容，不存在则创建
# 
with open("D:/studyPython/python-space/第五天/你好.txt","w",encoding="utf-8") as f:
    f.write("你好")
    
 # a → 追加写，不清空，在末尾加内容  如果文件存在就在末尾追加，如果不存在就新的创建文件
with open("D:/studyPython/python-space/第五天/你好.txt","a",encoding="utf-8") as f:
    f.write("\n晚上好好学习啊")
    
    #### f.flush() 刷新 调用此方法表示文件已经写入文件  write()只是保存到内存中