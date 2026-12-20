from days.base_part import BasePart

# # is an obstruction; no traces can pass through this tile.
# . is a damaged trace. A trace clearly was supposed to be here, but you can't tell what shape it needs to be.
# | is a vertical trace. It connects to the tiles above and below it.
# - is a horizontal trace. It connects to its left and right.
#
# The last four types of tiles are all corner-shaped traces:
# F connects to the tile below it and the tile to the right.
# 7 connects to the tile below it and the tile to the left.
# L connects to the tile above it and the tile to the right.
# J connects to the tile above it and the tile to the left.

def insertChar(char,index,string):
  return string[index] + char + string[index+1:]

class Part1(BasePart):
  def __init__(self):
    super().__init__(9, 1, test=True)

  def run(self):
    board = self.get_input_lines()

    traces_fixed = 0

    while True:
      for y, row in enumerate(board):
        for x, trace in enumerate(row):
          if trace == ".":
            up = False
            down = False
            right = None
            left = None
            if y != 0:
              match board[y-1][x]:
                case "|" | "F" | "7":
                  up = True

            if y != len(board)-1:
              match board[y+1][x]:
                case "|" | "J" | "L":
                  down = True
            if x != len(board[0]):
              match board[y][x+1]:
                case "-" | "J" | "7":
                  right = True
            if x != 0:
              match board[y][x-1]:
                case "-" | "L" | "F":
                  left = True

            faces = [up,right,down,left]
            def isOne(b):
              if b:
                return 1
              return 0
            total = sum(list(map(lambda x: isOne(x),faces)))
            if total != 2:
              continue

            if up and down:
              insertChar("|",x,board[y])





      if traces_fixed == 0: break

    total = 0

    for y, row in enumerate(board):
      for x, trace in enumerate(row):
        if trace == "." or trace == "#":
          continue
        match trace:
          case "|": total += 2 * (1 + y + (x*1000))
          case "-": total += 3 * (1 + y + (x*1000))
          case "F": total += 5 * (1 + y + (x*1000))
          case "7": total += 7 * (1 + y + (x*1000))
          case "L": total += 11 * (1 + y + (x*1000))
          case "J": total += 13 * (1 + y + (x*1000))

    return f"{total}"