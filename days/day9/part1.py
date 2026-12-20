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


class Part1(BasePart):
  def __init__(self):
    super().__init__(9, 1, test=True)

  def run(self):
    board = self.get_input_lines()

    traces_fixed = 0

    while True:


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