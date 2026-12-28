import re

tokens  = {
    "in": "zero",
    "out": "uno",
    "get": "uno",
    "set": "uno",
    "if": "duo",
    "jump": "uno",
    "true": "data",
    "false": "data",
    "null": "data",
    "add": "uno",
    "sub": "uno",
    "mul": "uno",
    "div": "uno",
    "delete": "uno",
    "import": "duo",
    "convert": "duo",
    "<int>": "type",
    "<str>": "type",
    "<log>": "type",

    "<char>": "type",
    "<float>": "type",
    "const": "duo",
    "swap": "duo",
    "replace": "duo",
    "mod": "uno",
    "up": "uno",
    "type": "duo",
    "_END": "go",
    "_START": "go",

    "lib": "duo",
    "start": "duo",
    "end": "zero",
    "case": "duo",
    "cycle": "duo",
    "@eq@": "add",
    "@letter@": "add",
    "@greater@": "add",
    "@is@": "add",
    "@not@": "add",

}

class Core:

    #init parametres
    
    def __init__(self):
        self.stesh = []
        self.x = 0
        self.y = 0
        self.loopTokens = {}
        self.constants = {}

    #lexer for text to tokenize array
    
    def lexer(self, code):

        res = []

        p = re.findall(r'[-+]?\d+[.]\d+|[-+]?\d+|<int>|<log>|<str>|<float>|<char>|\w+|"[^"]*"|#[^#]*#|/[^/]*/|:[^:]*:|@[^@]*@|\[[^\[\]]*\]', code)

        for i in p:
            if i in tokens:
                res.append([i, tokens[i]])
            elif i.startswith('"') and i.endswith('"'):
                res.append([i.replace('"', ''), "data"])
            elif i.startswith('/') and i.endswith('/'):
                res.append([i, "loop"])
            elif i.startswith(':') and i.endswith(':'):
                res.append([i, "constant"])
            elif re.fullmatch(r'[-+]?\d+[.]\d+', i) or re.fullmatch(r'[-+]?\d+', i):
                res.append([i, "data"])
            elif i.startswith('#') and i.endswith('#'):
                pass
            elif i.startswith('@') and i.endswith('@'):
                if i in ("@eq@", "@letter@", "@is@", "@not@", "@greater@"):
                    res.append([i, "add"])
                else:
                    print("ожидался токен или данные в позиции:" + str(i))
                    return []
            elif i.startswith('[') and i.endswith(']'):
                if i in ("[or]", "[and]", "[not]"):
                    res.append([i, "this"])
                else:
                    print("ожидался токен или данные в позиции:" + str(i))
                    return []
            else:
                print("ожидался токен или данные в позиции:" + str(i))
                return []
        print(res)
        return res

    #recursive parsing of a tokenized list

    def parseCMD(self, token):

        res = []

        val = token[self.x][0]
        typ = token[self.x][1]

        self.x += 1

        if typ in ("zero", "data", "type", "loop", "constant", "go", "add"):
            return [val]
        elif typ == "uno":
            arg = self.parseCMD(token)
            return [val, arg]
        elif typ == "duo":
            arg = self.parseCMD(token)
            arg2 = self.parseCMD(token)
            return [val, arg, arg2]


    def parser(self, tokenize_arr):
        self.x = 0
        res = []
        while self.x < len(tokenize_arr):
            res.append(self.parseCMD(tokenize_arr))
            if self.x >= len(tokenize_arr):
                break
        print(res)
        return res

    #running parsed list

    def runCMD(self, CMD):

        name = CMD[0]


        if len(CMD) == 1:


            if name == "in":
                return input()
            elif name == "end":
                

            if re.fullmatch(r'[-+]?\d+[.]\d+', name):
                return float(name)
            elif re.fullmatch(r'[-+]?\d+', name):
                return int(name)
            elif name == "_END":
                return len(self.stesh) - 1
            elif name == "_START":
                return 0
            elif name == "true":
                return True
            elif name == "false":
                return False
            elif name == "null":
                return None
            elif name in ("<int>", "<str>", "<log>", "<char>", "<float>"):
                return name
            elif name.startswith('/') and name.endswith('/'):
                return name
            elif name.startswith(':') and name.endswith(':'):
                return self.constants.get(name.replace(':', ''))
            else:
                return str(name)
        else:
            if name == "out":
                 arg = self.runCMD(CMD[1])
                 print(arg)
            elif name == "set":
                arg = self.runCMD(CMD[1])
                self.stesh.append(arg)
            elif name == "get":
                arg = self.runCMD(CMD[1])
                if arg < 0:
                    print("ошибка: число должно быть не отрицательным")
                    raise ValueError
                elif arg >= len(self.stesh):
                    print("ошибка: число должно быть не больше чем размер стеша")
                    raise ValueError
                return self.stesh[arg]
            elif name == "delete":
                arg = self.runCMD(CMD[1])
                self.stesh.pop(arg)
            elif name == "add":
                arg = self.runCMD(CMD[1])
                self.stesh[-1] += arg
            elif name == "sub":
                arg = self.runCMD(CMD[1])
                self.stesh[-1] -= arg
            elif name == "mul":
                arg = self.runCMD(CMD[1])
                self.stesh[-1] *= arg
            elif name == "div":
                arg = self.runCMD(CMD[1])
                self.stesh[-1] /= arg
            elif name == "mod":
                arg = self.runCMD(CMD[1])
                self.stesh[-1] %= arg
            elif name == "up":
                arg = self.runCMD(CMD[1])
                self.stesh[-1] **= arg
            elif name == "jump":
                arg = self.runCMD(CMD[1])
                self.y = self.loopTokens.get(arg)
            elif name == "if":
                arg = self.runCMD(CMD[1])
                arg2 = self.runCMD(CMD[2])
                if self.stesh[len(self.stesh) - 1] == arg:
                    self.y = self.loopTokens.get(arg2)
            elif name == "convert":
                arg = self.runCMD(CMD[1])
                arg2 = self.runCMD(CMD[2])
                if arg2 == "<int>":
                    self.stesh[arg] = int(self.stesh[arg])
                elif arg2 == "<str>":
                    self.stesh[arg] = str(self.stesh[arg])
                elif arg2 == "<log>":
                    self.stesh[arg] = bool(self.stesh[arg])
                elif arg2 == "<char>":
                    self.stesh[arg] = str(self.stesh[arg])[0]
                elif arg2 == "<float>":
                    self.stesh[arg] = float(self.stesh[arg])
            elif name == "const":
                arg = CMD[1][0]
                arg2 = self.runCMD(CMD[2])
                if arg not in self.constants:
                    self.constants.update({arg: arg2})
                else:
                    print(f"ошибка: константа {arg} существует")
                    raise ValueError
            elif name == "replace":
                arg = self.runCMD(CMD[1])
                arg2 = self.runCMD(CMD[2])
                self.stesh[arg] = arg2
            elif name == "swap":
                arg = self.runCMD(CMD[1])
                arg2 = self.runCMD(CMD[2])
                self.stesh[arg], self.stesh[arg2] = self.stesh[arg2], self.stesh[arg]
            else:
                print("what this is!?")
                return -1


    def run(self, code):
        c = self.parser(self.lexer(code))
        self.y = 0
        self.loopTokens = {}
        self.stesh = []
        self.constants = {}
        
        for i in range(len(c)):
            if len(c[i]) == 1 and c[i][0].startswith('/') and c[i][0].endswith('/'):
                self.loopTokens[c[i][0]] = i
        
        while self.y < len(c):
            self.runCMD(c[self.y])
            if self.y >= len(c):
                break
            self.y += 1
        return 0

    def startCodefromFile(self, path):
        with open(path, 'r') as file:
            self.run(file.read())




class LibCore:

    pass