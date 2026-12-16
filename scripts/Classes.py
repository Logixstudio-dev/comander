

class Vector2D:

    def __init__(self):

        self.y = 0
        self.x = 0


    def getLenght(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

    def getVector(self):
        return [self.x, self.y]

    def setVector(self, X, Y):
        self.x = X
        self.y = Y