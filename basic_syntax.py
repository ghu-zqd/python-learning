print("hello world")
print(input("who are you ?"))

num1 = int("11")#把字符串11转换为整数11
print(type(num1)))#type查看类型，类型为整数
num_1 = int("11.0")#把浮点数(小数)11.0转换为整数11
print(type(num1)))#type查看类型，类型为整数

num2 = float("11")#把字符串11转换为浮点数11.0
print(type(num2))#type查看类型，类型为浮点数
num_2 = float(11)#把整数11转换为浮点数11.0
print(type(num2))#type查看类型，类型为浮点数

num = str(11)#把整数11转换为字符串11
print(type(num))#type查看类型，类型为字符串
num_3 = str(11.0)#把浮点数11转换为字符串11
print(type(num))#type查看类型，类型为字符串

# input输入 print打印/输出
name = input("请告诉我，你是谁?")
print("我知道了，你是%s" %name)
name_1 = input("请告诉我，你是谁?")
print(f"我知道了，你是{name_1}" )

#布尔类型和比较运算符：
bool_1 = True#ture：真
bool_2 = False#false:假
print(f"bool变量内容是{bool_1}，类型为{type(bool_1)}")
print(f"bool变量内容是{bool_2}，类型为{type(bool_2)}")
#比较运算符：==、!=、>、<、>=、<=(相等，不相等，大于，小于，大于等于，小于等于)
num1 = 10
num2 = 10
print(f"10 == 10 的结果是：{num1 == num2}")
num3 = 12
num4 = 14
print(f"12 <= 14 的结果是：{num3 <= num4}")
