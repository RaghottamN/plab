import numpy as np
import heapq
GOAL=(1,2,3,4,5,6,7,8,0)
def manhattan(s):
  distance=0
  for i in range(9):
    tile=s[i]
    if(tile==0):
      continue
    row1=i//3
    col1=i%3
    row2=(tile-1)//3
    col2=(tile-1)%3
    distance+=(abs(row2 - row1) + abs(col2-col1))
  return distance
def solvable(s):
  count=0
  for i in range(9):
    for j in range(i+1,9):
      if s[i]!=0 and s[j]!=0 and s[i]>s[j]:
        count+=1
  return count%2==0

def neighbours(s):
  i=s.index(0)
  row=i//3
  col=i%3
  moves=[(-1,0),(1,0),(0,-1),(0,1)]
  for move in moves:
    dr=move[0]
    dc=move[1]
    nr=row+dr
    nc=col+dc
    if 0<=nr<3 and 0<=nc<3:
      j=nr*3 + nc
      b=list(s)
      b[i],b[j]=b[j],b[i]
      yield tuple(b)
def a_star(start):
  pq=[(manhattan(start),0,start)]
  cost={start:0}
  parent={start:None}
  while pq:
    f,g,s=heapq.heappop(pq)
    if g>cost[s]:
      continue
    if s==GOAL:
      path=[]
      current=s
      while current is not None:
        path.append(current)
        current=parent[current]
      path.reverse()
      for i in range(len(path)):
        state=path[i]
        print(state[0:3])
        print(state[3:6])
        print(state[6:9])
        print()
      
      return g
    for n in neighbours(s):
      new_g=g+1
      if n not in cost or new_g<cost[n]:
        cost[n]=new_g
        parent[n]=s
        new_f=new_g + manhattan(n)
        heapq.heappush(pq,(new_f,new_g,n))


s=(1,2,3,0,4,5,6,7,8)
print(a_star(s))
