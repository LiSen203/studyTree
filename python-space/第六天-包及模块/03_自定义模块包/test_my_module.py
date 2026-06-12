# import my_module
my_module.test(1,3)  # 4

# from my_module import test
if __name__ =="__main__":   # __name__内置变量 主要是用于form引入的时候防止自动运行下面test(1,6)
    test(1,6)



# python包
# 新建包以后 包内部会自动创建__init__.py文件

# 总结
# 1.什么是Python的包？
# 包就是个件夹，可以存放许多Python的模块（代码件），通过包，在逻辑上将批模块归为类，便使。
# 2._init_.py文件的作用？
# 创建包会默认动创建的件，通过这个件来表示个件夹是Python的包，而非普通的件夹。
# 3._all_变量的作用？
# 同模块中学习到的是个作用，控制impor*能够导入的内容