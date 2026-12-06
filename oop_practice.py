# 案例1
class Phone:
    def __init__(self,brand,price):
        self.brand = brand    # 手机品牌
        self.price = price    # 手机价格
        self.battery = 100    # 手机初始电量设为100%
    def play_game(self,minutes):
        """
        模拟玩手机游戏并扣除电量。

        Args:
            minutes (int): 玩游戏消耗的分钟数
        """
        self.battery = self.battery - minutes    # 每玩一定时间，电量相应扣除
        if self.battery <= 0:    # 检查电量是否耗尽(包含减到负数的情况)
            self.battery = 0     #兜底操作：电量不能为负数，强制归零
            print("您的手机没电了，请充电")    # 电量耗尽提示
            #注意这行在最左边无论有没有耗尽都会打印，用来展示当前状态
        print(f"玩了{minutes}分钟游戏,{self.brand}当前电量为:{self.battery}%")

    def charge(self):
        """将手机电量充满至100%."""
        self.battery = 100    # 充电将电量恢复至100%
        print(f"{self.brand}手机电量已充满,当前电量为:{self.battery}")    # 显示充电完成后的电量
my_phone = Phone("华为",6999)#实例化一台华为手机
my_phone.play_game(20)#玩20分钟游戏，电量变为80%
my_phone.play_game(300)#再玩300分钟游戏，电量变为-220%，电量超限，触发强制归零和提示
my_phone.charge()#充电，电量恢复至100%

# 案例2
class Book:
    def __init__(self,title,author):
        self.title = title
        self.author = author
        #默认属性:新书一上来肯定没被借走
        self.is_borrowed = False        
    def borrow(self):
        """借书"""
        if self.is_borrowed == False:
            self.is_borrowed = True
            print(f"成功借出《{self.title}》")
        else:            
            print(f"抱歉,《{self.title}》已被借走")
    def return_book(self):
        """还书"""
        self.is_borrowed == False #状态改回来
        print(f"《{self.title}》已归还")
# ---测试代码---
# 1.创建两本书对象
book1 = Book("Python入门","张三")
book2 = Book("面向对象编程","李四")
# 2.放到一个列表里管理
library = [book1,book2]
# 3.模拟操作
book1.borrow() #第一次借，应该成功
book2.borrow() #第二次借同一本书，
book1.return_book() #还书
book1.borrow() #再次借，又成功了
book2.borrow()#book2借出，成功(互不影响)

print("-" * 30)

# 4.进阶挑战：遍历列表，查看所有书的状态
for b in library:
    # 用三元运算符让输出更漂亮
    status = "已借出" if b.is_borrowed else "在馆可借"
    print(f"书名:《{b.title}》,作者:《{b.author}》,状态:《{status}》")


# 魔术方法的演示
# 演示python内置的各类魔术方法
class Student:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    #__str__魔术方法：类对象转变为字符串的行为 用途：把类对象转变为字符串，方便输出
    def __str__(self):
        return f"Student类对象,name{self.name},age{self.age}"
    # __it__魔术方法：类对象进行比较的行为 用途：比较两个类对象大于还是小于

    def __lt__(self,other):
        return  self.age < other.age#这里比较的是两个数字，所有可以正常使用<号
    
    # __le__魔术方法：类对象进行比较的行为 用途：比较两个类对象大于等于还是小于等于
    def __le__(self,other):
        return  self.age <= other.age
    
    # __eq__魔术方法：类对象进行比较的行为 用途：比较两个类对象是否相等
    def __eq__(self,other):
        return self.age == other.age 
    
stu1 = Student("悦悦",18)
print(stu1) #结果：Student类对象,name悦悦,age18
print(str(stu1)) #结果：Student类对象,name悦悦,age18

stu2 = Student("笨笨",15)
stu3 = Student("吉吉",18)
print(stu2 > stu3) #结果：False
print(stu2 < stu3) #结果：True

stu2 = Student("笨笨",15)
stu3 = Student("吉吉",18)
print(stu2 >= stu3) #结果：False
print(stu2 <= stu3) #结果：True

stu2 = Student("笨笨",15)
stu3 = Student("吉吉",18)
print(stu2 == stu3) #结果：False

# 演示面向对象封装思想中私有成员的使用
# 井定义一个类,内含私行成员变量和私行成员方法
class Phone:
    __current_voltage= 0.1 #当前手机运行电压
    def  __keep_single_core(self): #私有方法，只能在本类中使用
        print("让CPU以单核模式运行")
    def call_by_5g(self): #公有方法，可以在类外使用
        if self.__current_voltage >= 1: #调用私有成员变量
            print("5g通话已开启")
        else: #当前电压不足1，无法开启5g通话
            self.__keep_single_core() #访问私有方法，让CPU以单核模式运行，以节省电量
            print("电量不足,无法使用5g通话,并已设置为单核运行省电")

phone = Phone()
phone.call_by_5g()

phone = Phone() #实例化一个手机对象
# phone.__current_voltage() # # 类对象无法访问私有成员
print(phone.__current_voltage) # 类对象无法访问私有成员


# 演示面向对象：继承的基础语法
# 演示单继承
class Phone:
    IMET = None #序列号
    producer = "HM" #厂商
    def call_by_4g(self):
        print("4g通话")
class Phone2022(Phone): #Phone2022新类继承老类Phone
    fice_id = "10001" #面部识别id
    def call_by_5g(self):
        print("2022年新功能:5g通话")
phone = Phone2022()
print(phone.producer)
phone.call_by_4g()
phone.call_by_5g()

# 多继承
# Python的类之间也支持多继承，即一个类，可以继承多个父类
# 语法：class类名(父类1,父类2,父类3,...父类N):
#           类内容体

# 演示多继承
class Phone:
    IMET = None #序列号
    producer = "ITCAST" #厂商
    def call_by_4g(self):
        print("4g通话")
class NFCreader:
    nfc_type = "第五代"
    producer = "HM"
    def read_card(self):
        print("NFC读卡")
    def write_card(self):
        print("NFC写卡")
class RemoteControl:
    rc_type = "红外遥控"
    def control(self):
        print("红外遥控开启了")
class MyPhone(Phone,NFCreader,RemoteControl):#继承的方法最开始的优先级高
    pass#表示无内容

my_phone = MyPhone()
my_phone.call_by_4g()
my_phone.read_card()
my_phone.write_card()
my_phone.control()

print(my_phone.producer)#继承的方法最开始的优先级高
