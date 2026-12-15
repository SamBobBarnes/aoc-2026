from enum import Enum

from days.base_part import BasePart, Point

class Operation(Enum):
  Tilt = -1
  Between = 0
  From = 1
  IsAt = 2
  Ref = 3

class Constraint:
  coord:Point|None = None # `From` offset or `IsAt` actual
  operation:Operation = Operation.Tilt
  a_id:str|None = None # between ref a
  b_id:str|None = None # From ref and between ref b
  id:str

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

class Part2(BasePart):
  def __init__(self):
    super().__init__(7, 2)

  def run(self):
      input = self.get_input_lines()

      dirs = []
      constraints = {}
      refIds = []

      for line in input:
        dir = Constraint(line)
        if dir.id not in constraints:
          constraints[dir.id] = []
        constraints[dir.id].append(dir)

        if dir.operation == Operation.From:
          if dir.b_id is not None:
            if dir.b_id not in constraints:
              constraints[dir.b_id] = []
            if dir.coord is not None:
              coord_str = dir.coord.invert().to_string()

              constraints[dir.b_id].append(Constraint(f"{dir.b_id} is {coord_str[1:len(coord_str)-3]} from {dir.id}"))

      # def recurse(label:str) -> Point:
      #   dir:Direction = refs[label]
      #   if dir.operation == Operation.IsAt:
      #     if dir.coord is None:
      #       raise ValueError(f"{label} coord should be defined if operation == `IsAt`")
      #     return dir.coord

      #   if dir.operation == Operation.From:
      #     if dir.b_id == None:
      #       raise ValueError(f"{label} b_id should be defined if operation == `From`")
      #     coord = recurse(dir.b_id)
      #     if dir.coord == None:
      #       raise ValueError(f"{label} coord should be defined if operation == `From`")
      #     dir.coord += coord
      #     dir.operation = Operation.IsAt
      #     dir.b_id = None
      #     return dir.coord

      #   if dir.operation == Operation.Between:
      #     if dir.a_id == None:
      #       raise ValueError(f"{label} a_id should be defined if operation == `Between`")
      #     if dir.b_id == None:
      #       raise ValueError(f"{label} b_id should be defined if operation == `Between`")

      #     a_coord = recurse(dir.a_id)
      #     b_coord = recurse(dir.b_id)
      #     if abs(a_coord.x-b_coord.x) % 2 != 0 or abs(a_coord.y-b_coord.y) % 2 != 0:
      #       raise ValueError(f"the diff between {a_coord} and {b_coord} will not have an integer center")
      #     offset = Point(floor(abs(a_coord.x-b_coord.x)/2),floor(abs(a_coord.y-b_coord.y)/2))
      #     dir.coord = Point(min(a_coord.x,b_coord.x)+offset.x,min(a_coord.y,b_coord.y)+offset.y)
      #     dir.operation = Operation.IsAt
      #     dir.a_id = None
      #     dir.b_id = None
      #     return dir.coord

      #   raise ValueError(f"{label} has an invalid operation value of {dir.operation}")

      # return f"{recurse("X")}"
      return f""