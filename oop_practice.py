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
