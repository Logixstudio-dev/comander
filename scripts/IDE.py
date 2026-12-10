from tkinter import *
from tkinter import ttk
from tkinter import filedialog as fl
import scripts.Classes as cls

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

        self.open = ttk.Button(text="open", command=self.openfile)
        self.save = ttk.Button(text="save", command=self.savefile)
        self.strt = ttk.Button(text="start")
        self.input = Text()

        self.initMenu()

    def initMenu(self):
        self.file_menu = Menu(tearoff=0)
        self.file_menu.add_command(label="New")
        self.file_menu.add_command(label="Open", command=self.openfile)
        self.file_menu.add_command(label="Save", command=self.savefile)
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

        

        self.open.grid(column=0, row=0)
        self.save.grid(column=1, row=0)
        self.strt.grid(column=2, row=0)

        self.input.grid(column=0, row=2, columnspan=3, rowspan=3)

    def createFrame(self):

        frame = ttk.Frame(self.note, borderwidth=1)

    def openfile(self):
            with open(fl.askopenfilename(), 'r') as file:
                t = file.read()
                self.input.delete("1.0", END)
                self.input.insert("1.0", t)

    def savefile(self):
            with open(fl.asksaveasfilename(defaultextension=".cn"), 'w') as file:
                t = self.input.get("1.0", END)
                file.write(t)

    def startCode(self):
        t = self.input.get("1.0", END)
        return t


class MainWin(Window):
    pass

class SettingMenu(Window):
    pass
