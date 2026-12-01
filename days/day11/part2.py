from days.base_part import BasePart


class Part2(BasePart):
  def __init__(self):
    super().__init__(11, 2, test=True)

  def run(self):
    return "\n".join(self.get_input_lines())