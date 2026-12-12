
from days.base_part import BasePart

chars = ["r","o","y","g","b","v"]

class Part2(BasePart):
  def __init__(self):
    super().__init__(4, 2)

  def run(self):
    input = "".join(self.get_input_lines())
    total = 0
    # codes = self.get_input_lines()
    codes = [input]


    for code in codes:
      t = 0
      letters = {}
      for i,char in enumerate(code):
        if char != "?":
          letters[char] = 1
          t += 1
      if t <= 1:
        total += 1
      else:
        letters = letters.keys()
        for m in range(2,len(code)):
          set = ["?"]*m
          working = True
          for i in range(0,m):
            if not working:
              break
            for ci in range(0,len(code),m):
              if ci+i >= len(code):
                continue
              char = code[ci+i]
              if char == "?":
                continue
              if set[i] == "?":
                set[i] = char
                continue
              if set[i] != char:
                # print(f"len {m} doesnt work for {code}")
                working = False
                break

          for l in letters:
            if not l in set:
              working = False
          if working:
            # print(f"{m} works for {code}")
            total += m
            break

    return f"{total}"