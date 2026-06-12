# 九九乘法表（推荐版）
# 有多少行
for i in range(1, 10):
    # 每一行有几列
    for j in range(1, i + 1):
        # 每一行不换行
        print(f"{j}×{i}={j*i}\t", end=" ")
        # 结束后换行
    print()
