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
