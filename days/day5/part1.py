from math import floor
import re

from days.base_part import BasePart

def pressButton(num:str,button:str) -> str:
  if re.search(r"\[\d\]",button) != None:
    if num == "0":
      return button[1]
    return f"{num}{button[1]}"

  elif re.search(r"\[\/\d\]",button) != None:
    return f"{floor(int(num)/int(button[2]))}"

  elif re.search(r"\[\*\d\]",button) != None:
    return f"{int(num)*int(button[2])}"

  elif re.search(r"\[\d->\d\]",button) != None:
    if num == "0":
      return button[4]
    return num.replace(button[1],button[4])

  elif button == "[bksp]":
    if len(num) == 1:
      return num
    return num[0:len(num)-1]

  else:
    return f"{oct(int(num))}"[2:]

def getOptions(num:str,presses:int,buttons:list[str]) -> list[str]:
  list = [num]
  if presses < 3:
    for button in buttons:
      list.extend(getOptions(pressButton(num,button),presses + 1, buttons))
  return list


class Part1(BasePart):
  def __init__(self):
    super().__init__(5, 1)

  def run(self):
    buttons = self.get_input().split(" ")
    ops = sorted(list(map(lambda x: int(x),set(getOptions("0",0,buttons)))))
    for l in ops:
      print(l)
    total = sum(ops)


    return f"{total}"