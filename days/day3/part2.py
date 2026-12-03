from days.base_part import BasePart, Point

def getROR(p1,p2):
  return Point(p2.x-p1.x,p2.y-p1.y)

class Part2(BasePart):
  def __init__(self):
    super().__init__(3, 2)

  def run(self):
    forest = list(map(lambda x: list(map(lambda y: y == "#",x)), self.get_input_lines()))
    width = len(forest[0])
    height = len(forest)

    def isMatch(x,y):
      return forest[y][x]

    total = 0

    for p1 in [Point(x,y) for x in range(0,width-1) for y in reversed(range(0,height))]:
      if isMatch(p1.x,p1.y):
        for p2 in [Point(x,y) for x in range(p1.x,width) for y in reversed(range(0,p1.y))]:
          if p2 == p1:
            continue
          if isMatch(p2.x,p2.y):
            ror = getROR(p1,p2)
            if p2.x + abs(ror.y) >= width or p1.x + abs(ror.y) >= width:
              continue # rotated sq wont fit
            if ror.x+ p1.y >= height or ror.x + p2.y >= height:
              continue # bottom corner wont be in map
            if isMatch(p2.x+abs(ror.y),p2.y+ror.x) and isMatch(p1.x+abs(ror.y),p1.y+ror.x):
              total += 1




    return f"{total}"