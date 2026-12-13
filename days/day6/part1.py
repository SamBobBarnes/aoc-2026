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

    width = 0
    height = 0
    edge_i = 0

    edges[0].append(corners[0])
    current = grid[corners[0]][0]
    edges[0].append(current)

    while True:
      wire = list(filter(lambda x: (x in edge_nodes or x in corners) and x not in edges[edge_i] and (edge_i == 0 or x not in edges[edge_i-1]),grid[current]))[0]
      edges[edge_i].append(wire)
      if wire in corners:
        if len(edges[3]) > 0:
          break
        if edge_i == 0:
          width = len(edges[edge_i])
        elif edge_i == 1:
          height = len(edges[edge_i])
        edge_i += 1
        edges[edge_i].append(wire)

      current = wire

    center_w = floor(width/2)
    center_h = floor(height/2)

    top = edges[0][center_w]

    right = edges[1][center_h]

    bottom = edges[2][center_w]

    left = edges[3][center_h]

    def find_tails(current:int,path:list[int],depth:int,goal:int) -> list[int]:
      tails = []
      if depth == goal:
        return [current]
      wires = list(filter(lambda x: x not in path and x not in edge_nodes and x not in corners,grid[current]))
      for wire in wires:
        tails.extend(find_tails(wire,[*path,current],depth + 1, goal))
      return list(set(tails))

    top_tails = find_tails(top,[],0,center_h)
    bottom_tails = find_tails(bottom,[],0,center_h)
    left_tails = find_tails(left,[],0,center_w)
    right_tails = find_tails(right,[],0,center_w)

    center = list(filter(lambda x: x in bottom_tails and x in right_tails and x in left_tails,top_tails))[0]

    return f"{center}"