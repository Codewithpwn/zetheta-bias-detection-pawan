class Player:

    def __init__(self, name):

        self.name = name
        self.xp = 0
        self.level = 1


    def add_xp(self, amount):

        self.xp += amount

        if self.xp >= 100:
            self.level += 1
            self.xp = 0