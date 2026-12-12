from days.base_part import BasePart

chars = ["r","o","y","g","b","v"]

def isMatch(instrs,code):
  for i in range(0,len(code),len(instrs)):
    if code[i:len(instrs)] != instrs:
      for j in range(0,len(instrs)):
        if i + j < len(code) and code[i+j] != "?" and code[i+j] != instrs[j]:
          return False
  return True

def genInstrs(code_frag:str,depth:int = 0) -> list[str]:
  if depth == len(code_frag):
    return [code_frag]
  list = []
  if code_frag[depth] == "?":
    for char in chars:
      if depth+1 == len(code_frag):
        new_code = f"{code_frag[0:depth]}{char}"
      else:
        new_code = f"{code_frag[0:depth]}{char}{code_frag[depth+1:]}"
      list.extend(genInstrs(new_code,depth+1))
  else:
    list.extend(genInstrs(code_frag,depth+1))
  return list

def getCodeInstrs(code):
  for l in range(1,len(code)+1):
    list = genInstrs(code[0:l])
    for instr in list:
      if isMatch(instr,code):
        return instr
  return ""

class Part1(BasePart):
  def __init__(self):
    super().__init__(4, 1)

  def run(self):
    codes = self.get_input_lines()
    total = 0
    for code in codes:
      instr = getCodeInstrs(code)
      total += len(instr)

    return f"{total}"