# 第三方包：包可以包含堆的Python模块，每个模块内含许多的功能。所以，我们可以认为：一个包，就是堆同类型功能的集合体。
# •科学计算中常的：numpy包
# •数据分析中常用的：pandas包
# •数据计算中常的：pyspark、apache-flink包
# •图形可视化常用的：matplotlib、pyecharts
# •人工智能常用的：tensorflow


# ##########
# 一、安装
# 第三方包的安装非常简单，我们只需要使用Python内置的pip程序即可。
# 打开我们许久未的：命令提符程序，在输：pip install 包名称
# 即可通过络快速安装第三包

# 由于pip是连接的国外的站进包的下载，所以有的时候会速度很慢。
# 我们可以通过如下命令，让其连接国内的站进包的安装：
# pip install -i https://pypi.tuna.tsinghua.edu.cn/simple 包名称 
# https://pypi.tuna.tsinghua.edu.cn/simple是清华大学提供的一个网站，可供pip程序下载安装的第三方包
