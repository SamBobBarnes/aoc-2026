from days.base_part import BasePart

def insertChar(char,index,string):
  return string[:index] + char + string[index+1:]

class Part1(BasePart):
  def __init__(self):
    super().__init__(9, 1, test=True)

  def run(self):
    board = self.get_input_lines()

    board[0] = insertChar("F",0,board[0])
    board[0] = insertChar("7",len(board[0])-1,board[0])
    board[len(board)-1] = insertChar("L",0,board[len(board)-1])
    board[len(board)-1] = insertChar("J",len(board[0])-1,board[len(board)-1])

    traces_fixed = 0

    while True:
      for y, row in enumerate(board):
        for x, trace in enumerate(row):
          if trace != ".":
            continue
          up = 0
          down = 0
          right = 0
          left = 0
          if y != 0:
            match board[y-1][x]:
              case "|" | "F" | "7":
                up = 1
              case ".":
                up = -1

          if y != len(board)-1:
            match board[y+1][x]:
              case "|" | "J" | "L":
                down = 1
              case ".":
                down = -1
          if x != len(board[0])-1:
            match board[y][x+1]:
              case "-" | "J" | "7":
                right = 1
              case ".":
                right = -1
          if x != 0:
            match board[y][x-1]:
              case "-" | "L" | "F":
                left = 1
              case ".":
                left = -1


          faces = [up,right,down,left]
          def isOne(b):
            if b == 1:
              return 1
            return 0
          total = sum(list(map(lambda x: isOne(x),faces)))
          if total == 2:
            if up == 1:
              if down == 1:
                board[y] = insertChar("|",x,board[y])
                traces_fixed += 1
              elif right == 1:
                board[y] = insertChar("L",x,board[y])
                traces_fixed += 1
              elif left == 1:
                board[y] = insertChar("J",x,board[y])
                traces_fixed += 1
            elif down == 1:
              if right == 1:
                board[y] = insertChar("F",x,board[y])
                traces_fixed += 1
              elif left == 1:
                board[y] = insertChar("7",x,board[y])
                traces_fixed += 1
            elif right == -1 and left == 1:
              board[y] = insertChar("-",x,board[y])
              traces_fixed += 1

          if total < 2:
            if up == 0 and right == 0:
              board[y] = insertChar("7",x,board[y])
              traces_fixed += 1
            elif up == 0 and left == 0:
              board[y] = insertChar("F",x,board[y])
              traces_fixed += 1
            elif down == 0 and left == 0:
              board[y] = insertChar("L",x,board[y])
              traces_fixed += 1
            elif down == 0 and right == 0:
              board[y] = insertChar("J",x,board[y])
              traces_fixed += 1
            elif down == 0 and up == 0:
              board[y] = insertChar("-",x,board[y])
              traces_fixed += 1
            elif right == 0 and left == 0:
              board[y] = insertChar("|",x,board[y])
              traces_fixed += 1

      if traces_fixed == 0: break
      traces_fixed = 0

    total = 0

    for y, row in enumerate(board):
      for x, trace in enumerate(row):
        if trace == "." or trace == "#":
          continue
        match trace:
          case "|": total += 2 * (1 + y + (x*1000))
          case "-": total += 3 * (1 + y + (x*1000))
          case "F": total += 5 * (1 + y + (x*1000))
          case "7": total += 7 * (1 + y + (x*1000))
          case "L": total += 11 * (1 + y + (x*1000))
          case "J": total += 13 * (1 + y + (x*1000))

    return f"{total}"