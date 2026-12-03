import numpy as np
def f(x):
  return 9 - (x-3)**2
def hillClimb(x,step,iters=100):
  for i in range(iters):
    left=x-step
    right=x+step
    best=x
    if f(left)>f(best):
      best=left
    if f(right)>f(best):
      best=right
    if best==x:
      return x,f(x),i
    x=best
  return x,f(x),iters

iters=1000
x=1
step=1
res,val,iters=hillClimb(x,step,iters)
print(res)
print(val)
print(iters)