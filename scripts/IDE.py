from tkinter import *
from tkinter import ttk
from tkinter import filedialog as fl
import Classes as cls

class Window():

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

        self.open = ttk.Button(text="open")
        self.save = ttk.Button(text="save")
        self.strt = ttk.Button(text="start")
        self.input = Text()
        self.note = ttk.Notebook()

        self.initMenu()

    def initMenu(self):
        self.file_menu = Menu(tearoff=0)
        self.file_menu.add_command(label="New")
        self.file_menu.add_command(label="Open")
        self.file_menu.add_command(label="Save")
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Settings")
        self.file_menu.add_command(label="Exit")
                
        
        self.edit_menu = Menu(tearoff=0)
        
        
        self.view_menu = Menu(tearoff=0)


        self.other_menu = Menu(tearoff=0)
        
        
        self.menuUp.add_cascade(label="File", menu=self.file_menu)
        self.menuUp.add_cascade(label="Edit", menu=self.edit_menu)
        self.menuUp.add_cascade(label="View", menu=self.view_menu)
        self.menuUp.add_cascade(label="Other", menu=self.other_menu)

    def packingWigets(self):

        self.open.pack()
        self.save.pack()
        self.strt.pack()

        self.note.pack()

    def createFrame(self):

        frame = ttk.Frame(self.note, borderwidth=1)



class MainWin(Window):
    pass

class SettingMenu(Window):
    pass

w = Editor()

w.pos.setVector(300, 300)
w.size.setVector(600, 300)
w.name = "test"

w.packingWigets()

w.start()