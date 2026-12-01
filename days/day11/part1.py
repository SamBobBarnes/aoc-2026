from days.base_part import BasePart


class Part1(BasePart):
  def __init__(self):
    super().__init__(11, 1, test=True)

  def run(self):
    return "\n".join(self.get_input_lines())