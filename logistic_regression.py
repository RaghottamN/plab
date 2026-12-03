from sklearn.datasets import load_iris
import numpy as np
from sklearn.model_selection import train_test_split
import matplotlib.pyplot as plt

iris=load_iris()
X=iris.data[:,:2]
y=(iris.target==0).astype(int)
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.3,random_state=27)

def train(X,y):
    w=np.zeros(X.shape[1])
    b=0
    lr=0.1
    for i in range(1000):
        z=X@w + b
        p=1/(1 + np.exp(-z))
        error=p-y
        dw=X.T@error/len(X)
        db=np.sum(error)/len(X)
        w=w - lr*dw
        b=b - lr*db
    return w,b
def predict(X,w,b):
    z=X@w + b
    p=1/(1 + np.exp(-z))
    return (p>=0.5).astype(int)

w,b=train(X_train,y_train)
y_pred=predict(X_test,w,b)
plt.scatter(X_test[:,0],X_test[:,1],c=y_test)
plt.axline((0,-b/w[1]), slope=-w[0]/w[1])
plt.show()