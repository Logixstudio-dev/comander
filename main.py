import scripts.comanderCore as Core
import scripts.IDE as ide
import scripts.Classes



c = Core.Core()
w = ide.Editor()

w.pos.setVector(300, 300)
w.size.setVector(600, 300)
w.name = "Comander version 0.12a-01"
w.iconPath = "scripts/assets/images/icon.ico"

w.packingWigets()
w.strt["command"] = lambda : c.run(w.startCode())


w.start()