class Game(object):

    # 历史最高分
    top_score = 0

    def __init__(self, player_name) -> None:
        self.player_name = player_name

    @staticmethod
    def show_help():
        print("帮助信息：让僵尸进入大门")
    
    @classmethod
    def show_top_score(cls):
        cls.show_score()
        print("历史记录 %d" % cls.top_score)

    @classmethod
    def show_score(cls):
        print("11 %d")

    def start_game(self):
        Game.show_top_score()
        print("%s 开始游戏 %d" % (self.player_name, Game.top_score))


# 1.查看游戏的帮助信息
Game.show_help()

# 2.查看历史最高分
Game.show_top_score()

# 3.创建游戏对象
game = Game("小明")
game.start_game()