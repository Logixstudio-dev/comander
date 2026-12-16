import tkinter as tk
import Classes as cls

class Window:

    def __init__(self):

        self.win = tk.Tk()
        self.size = cls.Vector2D()
        self.pos = cls.Vector2D()
        self.name = ""

    def start(self):
        self.win.geometry(str(self.size.x) + "x" + str(size.y) + "+" + str(self.pos.x)  + "+" + str(self.pos.y))
        self.win.title = self.name
        self.win.mainloop()



class Editor(Window):
    pass



class MainWin(Window):
    pass

