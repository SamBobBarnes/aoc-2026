from days.base_part import BasePart


class Part2(BasePart):
  def __init__(self):
    super().__init__(8, 2, test=True)

  def run(self):
    input = self.get_input_lines()

    seed = input[0].split(" ")[1]
    # start = int(input[1].split(" ")[2]) + 100000000000000
    start = int(input[1].split(" ")[2]) + 80
    length = int(input[2].split(" ")[2])

    i = 0
    current_len:int = len(seed)

    # def extend_seed(seed:str,n:int) -> str:
    #   end = seed[n-1:n-1+n][::-1]
    #   return f"{seed[n:]}{end}"

    #TODO: keep track of chars with indices

    def extend_seed(seed:str,n:int) -> str:
          return f"{seed}{seed[n-1:n-1+n][::-1]}"

    n = 1
    while len(seed) < length + start:
      i = n-1
      current_len += n
      seed = extend_seed(seed,n)
      n += 1

    return f"{seed[start-1-i:start-1-i+length]}"