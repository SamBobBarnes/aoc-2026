from days.day8.part2 import get_termial_len, get_termial_root


def termial_roots():
  roots = [(1,1)]
  for i in range(2,56):
    if i <= 3:
      roots.append((i,2))
    elif i <= 6:
      roots.append((i,3))
    elif i <= 10:
      roots.append((i,4))
    elif i <= 15:
      roots.append((i,5))
    elif i <= 21:
      roots.append((i,6))
    elif i <= 28:
      roots.append((i,7))
    elif i <= 36:
      roots.append((i,8))
    elif i <= 45:
      roots.append((i,9))
    elif i <= 55:
      roots.append((i,10))
  return roots

def test_should_calculate_termial():
  for i,t in [(1,1),(2,3),(3,6),(4,10),(5,15),(6,21),(7,28),(8,36),(9,45),(10,55)]:
    assert get_termial_len(i) == t

def test_should_calculate_termial_root():
  for i,r in termial_roots():
    assert get_termial_root(i) == r