
from days.base_part import BasePart, Point

def create_arbitrary_grid_transformer(p1, p2, p3, q1, q2, q3):
  # 1. Source offsets from P1
  dx2, dy2 = p2.x - p1.x, p2.y - p1.y
  dx3, dy3 = p3.x - p1.x, p3.y - p1.y

  # 2. Target offsets from Q1
  X2, Y2 = q2.x - q1.x, q2.y - q1.y
  X3, Y3 = q3.x - q1.x, q3.y - q1.y

  # 3. Common denominator (using integer division // since results are exact integers)
  D = (dx2 * dy3) - (dy2 * dx3)
  if D == 0:
    raise ValueError("The 3 reference points cannot be in a straight line.")

  # 4. Solve for the unit directions (each will be -1, 0, or 1)
  ux = ((X2 * dy3) - (X3 * dy2)) // D
  uy = ((Y2 * dy3) - (Y3 * dy2)) // D

  vx = ((dx2 * X3) - (dx3 * X2)) // D
  vy = ((dx2 * Y3) - (dx3 * Y2)) // D

  # 5. Return the simple point-mover function
  def transform(x, y):
    dx = x - p1.x
    dy = y - p1.y

    new_x = q1.x + (dx * ux) + (dy * vx)
    new_y = q1.y + (dx * uy) + (dy * vy)
    return (new_x, new_y)

  return transform

class Part2(BasePart):
  def __init__(self):
    super().__init__(6, 2)

  def run(self):
      rotation_coords = [Point(47,30),Point(29,59),Point(56,35)]
      loc_to_find = 2026
      if self.test:
        rotation_coords = [Point(11,20),Point(10,22),Point(12,20)]
        loc_to_find = 7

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
      key_nodes:list[Point] = [Point(0,0),Point(0,0),Point(0,0),Point(0,0)]

      for y in range(0,2):
        for x,current in enumerate(node_map[y]):
          if current < 4:
            key_nodes[current-1] = Point(x,y)
          if current == loc_to_find:
            key_nodes[3] = Point(x,y)

      while True:

        top = node_map[row-1][col]
        left = node_map[row][col-1]
        top_left = node_map[row-1][col-1]
        top_wires = grid[top]
        left_wires = grid[left]

        if row == 1 and top in corners: # set width after top row is complete
          width = len(node_map[0])

        current = next(filter(lambda x: x in left_wires and x != top_left,top_wires))

        # collect key points
        if current < 4:
          key_nodes[current-1] = Point(col,row)
        if current == loc_to_find:
          key_nodes[3] = Point(col,row)

        node_map[row].append(current)
        if current in corners:
          break
        if current in edge_nodes and col == width - 1:
          next_row0 = next(filter(lambda x: x != node_map[row-1][0] and x != node_map[row][1],grid[node_map[row][0]]))
          row += 1
          node_map.append([next_row0])

          if next_row0 < 4:
            key_nodes[next_row0-1] = Point(0,row)
          if next_row0 == loc_to_find:
            key_nodes[3] = Point(0,row)
          col = 0

        col += 1
        if row == 1 and top not in corners:
          current = next(filter(lambda x: x != current and x != top_left,top_wires))
          if current < 4:
            key_nodes[current-1] = Point(col,row-1)
          if current == loc_to_find:
            key_nodes[3] = Point(col,row-1)
          node_map[0].append(current)

      height = len(node_map)

      move = create_arbitrary_grid_transformer(key_nodes[0],key_nodes[1],key_nodes[2],rotation_coords[0],rotation_coords[1],rotation_coords[2])
      goal = move(key_nodes[3].x,key_nodes[3].y)

      return f"{goal}"