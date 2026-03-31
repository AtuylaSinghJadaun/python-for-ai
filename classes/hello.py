class foot_ball_player:
    def __init__(self, name):
        self.name = name
    
    def play(self):
        print(f"my name is {self.name} and i am playing football")


class goal_keeper(foot_ball_player):
    def __init__(self, name):
        super().__init__(name)
        self.role = "goal keeper"
    
    def catch_ball(self):
        print(f"{self.name} is catching the ball")


class defender(foot_ball_player):
    def __init__(self, name):
        super().__init__(name)
        self.role = "defender"

    def slide_tackle(self):
        print(f"{self.name} is performing a slide tackle")

class striker(foot_ball_player):
    def __init__(self, name):
        super().__init__(name)
        self.role = "striker"

    def shoot_goal(self):
        print(f"{self.name} is shooting a goal")


lamine = defender("lamine")
ronaldo = striker("ronaldo")
mbappe = goal_keeper("mbappe")

lamine.play()
lamine.slide_tackle()
ronaldo.play()
ronaldo.shoot_goal()
ronaldo.shoot_goal()
