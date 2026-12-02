from days.base_part import BasePart

def getPos(char):
  match char:
    case "r": return 0
    case "o": return 1
    case "y": return 2
    case "g": return 3
    case "b": return 4
    case "v": return 5
    case _: raise Exception(f"Invaid character to pass {char}")

class Part1(BasePart):
  def __init__(self):
    super().__init__(2, 1)
    self.waypoints = "roygbv"
    self.length = len(self.waypoints)

  def run(self):
    program = self.get_input()
    total = 0
    pos = 0

    for char in list(program):
      next_pos = getPos(char)
      if next_pos == pos:
        total += self.length
      elif next_pos > pos:
        total += next_pos - pos
      else:
        total += self.length - pos + next_pos

      pos = next_pos

    return f"{total}"