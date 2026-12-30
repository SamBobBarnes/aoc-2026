from days.base_part import BasePart

def meets_crit(crit,acc):
  if crit[7] == ">":
    if acc <= int(crit[8]):
      return False
  else:
    if acc >= int(crit[8]):
      return False
  return True

# TODO: try tracking ranges
class Part2(BasePart):
  def __init__(self):
    super().__init__(11, 2)

  def run(self):
    instructions = self.get_input_lines()
    acc_list = [2026]
    temp_list = []

    for inst in reversed(instructions):
      parts = inst.split(" ")
      for i in range(len(acc_list)):
        y = acc_list[i]
        if parts[2] == "acc":
          if parts[3] == "+": # acc = acc + x
            acc = y - int(parts[4])
          else: # acc = acc - x
            acc = y + int(parts[4])
        else:
          if parts[3] == "+": # acc = x + acc
            acc = y - int(parts[2])
          else: # acc = x - acc
            acc = -(y - int(parts[2]))
        if len(parts) > 5:
          if not meets_crit(parts,y):
            temp_list.append(y)
          if meets_crit(parts,acc):
            temp_list.append(acc)
        else:
          temp_list.append(acc)
      acc_list = temp_list.copy()
      temp_list = []

    return f"{len(acc_list)}"