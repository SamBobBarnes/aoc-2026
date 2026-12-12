from math import floor
import re

from days.base_part import BasePart

nums = [0]

def pressButton(num:str,button:str) -> str:
  result = ""
  if re.search(r"\[\d\]",button) != None:
    if num == "0":
      return button[1]
    result = f"{num}{button[1]}"

  elif re.search(r"\[\/\d\]",button) != None:
    result = f"{floor(int(num)/int(button[2]))}"

  elif re.search(r"\[\*\d\]",button) != None:
    result = f"{int(num)*int(button[2])}"

  elif re.search(r"\[\d->\d\]",button) != None:
    if num == "0":
      result = button[4]
    else:
      result = num.replace(button[1],button[4])

  elif button == "[bksp]":
    if len(num) == 1:
      result = num
    else:
      result = num[0:len(num)-1]

  else:
    result = f"{oct(int(num))}"[2:]

  if len(result) > 4:
    return num
  return result

def getOptions(num:str,buttons:list[str]) -> int:
  nums_generated = 0
  for button in buttons:
    new_num = pressButton(num,button)
    if int(new_num) in nums:
      continue
    nums.append(int(new_num))
    nums_generated += 1
  return nums_generated

class Part2(BasePart):
  def __init__(self):
    super().__init__(5, 2)

  def run(self):
    buttons = self.get_input().split(" ")
    nums_generated = -1
    while nums_generated != 0:
      nums_generated = 0
      for num in nums:
        nums_generated += getOptions(f"{num}",buttons)
    ops = sorted(list(set(nums)))

    total = sum(ops)
    return f"{total}"