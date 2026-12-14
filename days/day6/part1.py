
from math import floor

from days.base_part import BasePart

class Part1(BasePart):
  def __init__(self):
    super().__init__(6, 1)

  def run(self):
    conns = self.get_input_lines()
    grid = {}
    for conn in conns:
      light = int(conn.split("-")[0])
      wires = list(map(lambda x: int(x),conn.split("-")[1].split(",")))
      if light in grid:
        grid[light].extend(wires)
      else:
        grid[light] = wires
      for wire in wires:
        if wire in grid:
          grid[wire].append(light)
        else:
          grid[wire] = [light]

    corners:list[int] = []
    edge_nodes:list[int] = []
    edges:list[list[int]] = [[],[],[],[]]
    for id,wires in grid.items():
      if len(wires) == 2:
        corners.append(id)
      elif len(wires) == 3:
        edge_nodes.append(id)

    row = 1
    col = 1

    width = 0
    node_map:list[list[int]] = [[corners[0],grid[corners[0]][0]],[grid[corners[0]][1]]]
    while True:

      top = node_map[row-1][col]
      left = node_map[row][col-1]
      top_left = node_map[row-1][col-1]
      top_wires = grid[top]
      left_wires = grid[left]

      if row == 1 and top in corners: # set width after top row is complete
        width = len(node_map[0])

      current = next(filter(lambda x: x in left_wires and x != top_left,top_wires))
      node_map[row].append(current)
      if current in corners:
        break
      if current in edge_nodes and col == width - 1:
        next_row0 = next(filter(lambda x: x != node_map[row-1][0] and x != node_map[row][1],grid[node_map[row][0]]))
        row += 1
        node_map.append([next_row0])
        col = 0

      col += 1
      if row == 1 and top not in corners:
        current = next(filter(lambda x: x != current and x != top_left,top_wires))
        node_map[0].append(current)

    height = len(node_map)


    return f"{node_map[floor(height/2)][floor(width/2)]}"