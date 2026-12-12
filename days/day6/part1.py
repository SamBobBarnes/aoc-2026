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
    counts = {1:0,2:0,3:0,4:0}
    for light in grid.values():
      counts[len(light)] += 1
    for i,count in counts.items():
      print(f"{i}:{count}")
    return ""