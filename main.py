import scripts.comanderCore as Core
import scripts.IDE as ide
import scripts.Classes



c = Core.Core()
print("input path from code (file)\n")
inPath = input()
print("programm starded!\n")
c.startCodefromFile(inPath)