from days.base_part import BasePart


class Part1(BasePart):
  def __init__(self):
    super().__init__(8, 1)

  def run(self):
    input = self.get_input_lines()

    seed = input[0].split(" ")[1]
    start = int(input[1].split(" ")[2])
    length = int(input[2].split(" ")[2])

    def extend_seed(seed:str,n:int) -> str:
      return f"{seed}{seed[n-1:n-1+n][::-1]}"

    n = 1
    while len(seed) < length + start:
      seed = extend_seed(seed,n)
      n += 1


    return f"{seed[start-1:start-1+length]}"

