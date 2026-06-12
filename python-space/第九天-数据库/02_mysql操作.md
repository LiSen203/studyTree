## 数据插入 INSERT

```
`#仅插入id列数据
INSERT INTO student(id) VALUES(10001),(10002),(10003)
#插入全部列数据
INSERT INTo student(（id，name，age）VALUES(10001，'周杰轮'，31)，(10002，'王力鸿'，33)，（10003，'林俊节'，26)
#插入全部列数据，快捷写法
INSERT INTO student VALUES(10001，'周杰轮'，31)，（10002，'王力鸿'，33），(10003，'林俊节'，26)

`

```

## 更新数据库值

<!-- update student set name =张学油' where id='' -->

# 删除数据库名称

<!-- DELETE FROM 表名称 [WHERE 条件判断] -->
