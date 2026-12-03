import numpy as np
import math
pruned=set()
leaves=[]
def minmax(total,is_ai,alpha,beta):
  if total>=20:
    leaves.append(total)
    if is_ai:
      return 1
    else:
      return -1
  #ai is maximizing
  if is_ai:
    best=-math.inf
    for i in range(1,4):
      score=minmax(total+i,False,alpha,beta)
      best=max(score,best)
      alpha=max(alpha,best)
      if alpha>=beta:
        pruned.add(total+i)
        break
  else:
    best=math.inf
    for i in range(1,4):
      score=minmax(total+i,True,alpha,beta)
      best=min(best,score)
      beta=min(beta,best)
      if alpha>=beta:
        pruned.add(total+i)
        break

  return best
total=0
best_score=-math.inf
while total<=20:
  print("Human move: ")
  h_move=int(input())
  total+=h_move
  if(total>=20):
    print("AI WINS!!!")
    break
  best_move=-1
  best_score=-math.inf
  for i in range(1,4):
    score=minmax(total+i,False,-math.inf,math.inf)
    if score > best_score:
      best_score=score
      best_move=i
  print("AI move: ",best_move)
  total+=best_move
  if(total>=20):
    print("Human wins!!!")
    break
print(sorted(pruned))
print("Leaves: ",sorted(set(leaves)))
print(best_score)





      





    