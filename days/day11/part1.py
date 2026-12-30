from days.base_part import BasePart


class Part1(BasePart):
  def __init__(self):
    super().__init__(11, 1,True)

  def run(self):
    instructions = self.get_input_lines()
    acc = 2026

    for inst in instructions:
      parts = inst.split(" ")
      if len(parts) > 5:
        if parts[7] == ">":
          if acc <= int(parts[8]):
            continue
        else:
          if acc >= int(parts[8]):
            continue
      if parts[2] == "acc":
        if parts[3] == "+":
          acc += int(parts[4])
        else:
          acc -= int(parts[4])
      else:
        if parts[3] == "+":
          acc = int(parts[2]) + acc
        else:
          acc = int(parts[2]) - acc

    return f"{acc}"