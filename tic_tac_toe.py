import math                                            
#Computer=X human=O
#0 1 2
#3 4 5
#6 7 8
WINS=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
def winner(b):
  for x,y,z in WINS:
    if b[x]!=' ' and b[x]==b[y] and b[y]==b[z]:
      return b[x]
  return None

def print_board(b):
  for i in range(9):
    print(b[i],end=' ')
    if (i+1)%3==0:
      print()
  print()
def game_over(b):
  w=winner(b)
  if w=='X':
    print("Computer wins!!")
    return True
  if w=='O':
    print("Human wins!!")
    return True
  if ' ' not in b:
    print('Draw')
    return True
  return False


def minmax(b,depth,computer):
  w=winner(b)
  if w=='X':
    return 10-depth
  if w=='O':
    return depth-10
  if ' ' not in b:
    return 0
  if computer:
    best=-100
    for i in range(9):
      if b[i]==' ':
        b[i]='X'
        score=minmax(b,depth+1,False)
        b[i]=' '
        if score>best:
          best=score
  else:
    best=100
    for i in range(9):
      if b[i]==' ':
        b[i]='O'
        score=minmax(b,depth+1,True)
        b[i]=' '
        if score<best:
          best=score
  return best
b=[' ']*9
while not game_over(b):
  print_board(b)
  print("Human move: ")
  h_move=int(input())
  b[h_move]='O'
  if game_over(b):
    print_board(b)
    break
  best=-100
  best_move=-1
  for i in range(9):
    if b[i] == ' ':
      b[i]='X'
      score=minmax(b,0,False)
      b[i]=' '
      if score>best:
        best=score
        best_move=i
  b[best_move]='X'
  print("AI move: ",best_move)
  if game_over(b):
    print_board(b)
    break
    


    