from tkinter import *
from tkinter import ttk
from tkinter import filedialog as fl
import Classes as cls

class Window:

    def __init__(self):

        self.win = Tk()
        self.size = cls.Vector2D()
        self.pos = cls.Vector2D()
        self.name = ""
        self.iconPath = ""
        self.menuUp = Menu()

    def start(self):
        self.win.geometry(str(self.size.x) + "x" + str(self.size.y) + "+" + str(self.pos.x)  + "+" + str(self.pos.y))
        self.win.title(self.name)
        self.win.iconbitmap(self.iconPath)
        self.win.config(menu=self.menuUp)
        self.win.mainloop()



class Editor(Window):

    def __init__(self):
        super().__init__()

        self.open = Button()
        self.save = Button()
        self.strt = Button()
        self.input = Text()
        self.note = ttk.Notebook()

        self.file_menu = Menu(tearoff=0)
        self.file_menu.add_command(label="New")
        self.file_menu.add_command(label="Open")
        self.file_menu.add_command(label="Save")
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Settings")
        self.file_menu.add_command(label="Exit")

        self.menuUp.add_cascade(label="File", menu=self.file_menu)
        self.menuUp.add_cascade(label="Edit", menu=self.file_menu)
        self.menuUp.add_cascade(label="View")



    



class MainWin(Window):
    pass


w = Editor()

w.pos.y = 150
w.pos.x = 150
w.size.x = 600
w.size.y = 300
w.name = "test"

w.start()