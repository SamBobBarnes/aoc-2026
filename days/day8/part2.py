from cmath import sqrt
from math import ceil

from days.base_part import BasePart

def get_termial_len(n:int,seed_len:int):
  return seed_len + (n*(n+1)//2)

def get_termial_root(length:int):
  return ceil((sqrt(8*length+1)-1).real/2)

class Part2(BasePart):
  def __init__(self):
    super().__init__(8, 2, test=True)

  def run(self):
    input = self.get_input_lines()

    seed = input[0].split(" ")[1]
    # start = int(input[1].split(" ")[2]) + 100000000000000
    start = int(input[1].split(" ")[2])
    length = int(input[2].split(" ")[2])

    max_n = get_termial_root(start + length)

    #TODO: work out a recursive fn to find the original index

    return f""