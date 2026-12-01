from days.base_part import BasePart


class Part1(BasePart):
  def __init__(self):
    super().__init__(1, 1)

  def run(self):
    nums = map(lambda x: int(x),self.get_input_lines())

    common = {}
    for num in nums:
      if num in common:
        common[num]+=1
      else:
        common[num] = 1

    num_occurences = list(common.items())
    ranked_list = sorted(num_occurences, key=lambda x: -x[1])

    total =  ranked_list[0][0] * ranked_list[1][0] * ranked_list[2][0]

    return f"{total}"