from days.base_part import BasePart


class Part1(BasePart):
  def __init__(self):
    super().__init__(3, 1)

  def run(self):
    forest = list(map(lambda x: list(map(lambda y: y == "#",x)), self.get_input_lines()))
    width = len(forest[0])
    height = len(forest)

    def isMatch(x,y):
      return forest[y][x]

    total = 0

    for y in range(0,height-1):
      for x in range(0,width-1):
        if isMatch(x,y):
          for i in range(1,min(width-x,height-y)):
            if isMatch(x+i,y) and isMatch(x+i,y+i) and isMatch(x,y+i):
              total += 1



    return f"{total}"