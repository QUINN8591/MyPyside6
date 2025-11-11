class person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
     return f"Hello, my name is {self.name} and I am {self.age} years old." 
p1 = person("Alice", 30)
print(p1.introduce())

name=getattr(p1, 'name') # 输出: Alice
print(name)
age=hasattr(p1, 'age') # 输出: True
print(age)

newname=setattr(p1, 'name', 'Bob') # 输出: None
newname=getattr(p1, 'name') # 输出: Bob
print(p1.name)

# 2. 动态调用方法
method = getattr(p1, 'introduce')
print(method())  # 输出: Hello, my name is Bob and I am 30 years old.

# 1. 删除属性
delattr(p1, 'age')
print(hasattr(p1, 'age'))  # 输出: False

# 3. 获取对象类型
type_name = type(p1)
print(type_name)  # 输出: <class '__main__.person'>

# 4. 判断对象类型
print(isinstance(p1, person))  # 输出: True

# 5. 查看对象所有属性和方法
dir_list = dir(p1)
print(dir_list)

# 6. 查看对象属性字典
print(p1.__dict__)