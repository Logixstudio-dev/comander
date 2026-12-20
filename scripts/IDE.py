from tkinter import *
from tkinter import ttk
from tkinter import filedialog as fl
import scripts.Classes as cls
import os


class Window():

    def __init__(self):

        self.isMain = True

        if self.isMain:
            self.win = Tk()
        else:
            self.win = Toplevel()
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

        self.isMain = True

        self.open = ttk.Button(text="open", command=self.openfile)
        self.save = ttk.Button(text="save", command=self.savefile)

        self.strt = ttk.Button(text="start")
        self.new = ttk.Button(text="+", command=self.createFrame)
        self.close = ttk.Button(text="x", command=self.closeFrame)
        self.note = ttk.Notebook()

        self.initMenu()
        self.packingWigets()
        self.createFrame()

    
    def initMenu(self):
        self.file_menu = Menu(tearoff=0)
        self.file_menu.add_command(label="New")
        self.file_menu.add_command(label="Open", command=self.openfile)
        self.file_menu.add_command(label="Save", command=self.savefile)
        self.file_menu.add_separator()
        self.file_menu.add_command(label="Settings", command=self.openSetting)
        self.file_menu.add_command(label="Exit")
                
        
        self.edit_menu = Menu(tearoff=0)
        
        
        self.view_menu = Menu(tearoff=0)


        self.other_menu = Menu(tearoff=0)
        
        
        self.menuUp.add_cascade(label="File", menu=self.file_menu)
        self.menuUp.add_cascade(label="Edit", menu=self.edit_menu)
        self.menuUp.add_cascade(label="View", menu=self.view_menu)
        self.menuUp.add_cascade(label="Other", menu=self.other_menu)

    def packingWigets(self):

        

        self.open.grid(column=0, row=0, sticky="ew")
        self.save.grid(column=1, row=0, sticky="ew")
        self.strt.grid(column=2, row=0, sticky="ew")
        self.new.grid(column=0, row=1, sticky="ew")
        self.close.grid(column=1, row=1, sticky="ew")
        self.note.grid(column=0, row=2, columnspan=3, sticky="ew")

    def createFrame(self):

        frame = ttk.Frame(self.note, borderwidth=1)
        text = Text(frame)
        text.pack()
        frame.pack()
        self.note.add(frame, text="null(*)")
        self.note.select(frame)

    def closeFrame(self):
        self.note.forget(self.note.select())


    def openfile(self):
            with open(fl.askopenfilename(), 'r') as file:
                t = file.read()
                node = self.getText()
                node.delete("1.0", END)
                node.insert("1.0", t)
                self.note.tab(self.note.select(), text=os.path.basename(file.title))

    def savefile(self):

            f = fl.asksaveasfilename(defaultextension=".cn", filetypes=[("CN files", ".cn"), ("all files", "*")])
            with open(f, 'w') as file:
                s = self.getText()
                t = s.get("1.0", END)
                file.write(t)
                self.note.tab(self.note.select(), text=os.path.basename(file.name))

    def getText(self):
        c = self.note.select()
        f = self.win.nametowidget(c)
        return f.winfo_children()[0]

    def startCode(self):
        t = self.getText()
        s = t.get("1.0", END)
        return s

    def openSetting(self):
        s = SettingMenu()
        s.packingSetting()
        s.start()
        
        


class MainWin(Window):
    pass

class SettingMenu(Window):

    def __init__(self):
        super().__init__()

        self.isMain = False

        self.notebook = ttk.Notebook(self.win)

        self.graphSettings = Frame(self.notebook)
        self.generalSettings = Frame(self.notebook)

        self.generalSettings.pack()
        self.graphSettings.pack()

        self.notebook.add(self.generalSettings, text="General")
        self.notebook.add(self.graphSettings, text="Graphics")
        
        self.notebook.grid(row=0, column=0, columnspan=1, rowspan=3)
        


    def packingGeneralSetting(self):

        savingPath = ttk.Entry(self.generalSettings)


    


