from cmath import sqrt
from math import ceil

from days.base_part import BasePart


def get_termial_len(n:int,seed_len:int = 0):
  """
  Gets the total of the Termial for a given n + the original seed_len

  Args:
    n: the number of steps into the termial function
    seed_len: offset to add to the total
  """
  return seed_len + (n*(n+1)//2)


def get_termial_root(i:int):
  """
  Gets the root of the encapsulating termial step for a given length

  Args:
    i: 1 based position to find the next root for
  """
  return ceil((sqrt(8*i+1)-1).real/2)


def find_root(i:int,seed_len:int):
  if i < seed_len:
    return i
  n = get_termial_root(i-seed_len+1)
  n_min1_len = get_termial_len(n-1,seed_len)
  offset = i-1 - n_min1_len
  original_pos = n-1+n - offset-1

  return find_root(original_pos,seed_len)

class Part2(BasePart):
  def __init__(self):
    super().__init__(8, 2, test=True)

  def run(self):
    input = self.get_input_lines()

    seed = input[0].split(" ")[1]
    # start = int(input[1].split(" ")[2]) + 100000000000000
    start = int(input[1].split(" ")[2])
    length = int(input[2].split(" ")[2])

    password = ""

    for i in range(start-1,start+length-1):
      password = f"{password}{seed[find_root(i,len(seed))]}"

    #                                                                      v vvvvvvv
    # abcde a cb edc caed ebcae cdebca accdebc deaccdeb bedeaccde acbedeaccd ceacbedeacc
    # 01234 5 67 890 1234 56789 012345 6789012 34567890 123456789 0123456789 01234567890
    # 0            1            2          3          4           5          6         7

    return password