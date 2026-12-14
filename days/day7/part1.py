from enum import Enum

from days.base_part import BasePart, Point

class Operation(Enum):
  Tilt = -1
  Between = 0
  From = 1
  IsAt = 2

class Direction:
  coord:Point|None = None
  operation:Operation = Operation.Tilt
  a_id:str|None = None
  b_id:str|None = None

  def __init__(self,line:str):
    parts = line.split(" ")
    self.id = parts[0]
    if parts[2] == "between":
      self.operation = Operation.Between
      self.a_id = parts[3]
      self.b_id = parts[5]
    elif parts[2] == "at":
      self.operation = Operation.IsAt
      coords = parts[3].split(",")
      self.coord = Point(int(coords[0]),int(coords[1]))
    else:
      self.operation = Operation.From
      parts[2].replace("+","")
      coords = parts[2].split(",")
      self.coord = Point(int(coords[0]),int(coords[1]))
      self.b_id = parts[4]


class Part1(BasePart):
  def __init__(self):
    super().__init__(7, 1, True)

  def run(self):
    input = self.get_input_lines()

    refs = {}

    shovel = next(filter(lambda x: x.startswith("SHOVEL"),input))

    # todo: recurse back from shovel until all bits have locations




    return f""