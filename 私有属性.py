


class Circle:
    def __init__(self, radius):
        self._radius = radius   # 实际存储的值

    @property
    def radius(self):           # 变成“只读属性”
        return self._radius

    @radius.setter
    def radius(self, value):   # 允许赋值时自动校验
        if value <= 0:
            raise ValueError("半径必须大于0")
        self._radius = value

# 使用
c = Circle(5)
print(c.radius)    # 5，像访问属性一样
c.radius = 10      # 自动触发 setter 校验
print(c.radius)    # 10
# c.radius = -1    # 会抛出异常



class Person:
    def __init__(self):
        self.__name = ""

    @property
    def name(self):
        return self.__name

    @name.setter
    def name(self, value):
        if isinstance(value, str) and value.strip():
            self.__name = value.strip()
        else:
            raise ValueError("姓名必须是非空字符串")

# 使用
p = Person()
#p.name = "  Alice  "   # 自动去空格
p.name = "   "   # 自动去空格
print(p.name)          # Alice