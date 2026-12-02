from days.base_part import BasePart
from days.day2.part1 import getPos


class Part2(BasePart):
  def __init__(self):
    super().__init__(2, 2)
    self.waypoints = "roygbv"
    self.length = len(self.waypoints)

  def run(self):
    program = self.get_input()
    options = {}
    total = 0
    pos = 0

    for char in list(program):
      if char in options:
        options[char] += 1
      else:
        options[char] = 1

    while sum(options.values()) > 0:
      max_dist = 0
      max_char = ""
      for char,left in options.items():
        dist = 0
        if left == 0:
          continue
        next_pos = getPos(char)
        if next_pos == pos:
          dist = self.length
        elif next_pos > pos:
          dist =  next_pos - pos
        else:
          dist = self.length - pos + next_pos
        if dist > max_dist:
          max_dist = dist
          max_char = char

      total += max_dist
      options[max_char] -= 1
      pos = (pos + max_dist) % self.length



    return f"{total}"