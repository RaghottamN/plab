from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import numpy as np
import matplotlib.pyplot as plt
iris=load_iris()
X=iris.data
y=iris.target
class_names=iris.target_names

def kmeans(X,k):
    centroids=X[:k]
    for i in range(1000):
        distances=np.linalg.norm(X[:,None] - centroids,axis=2)
        labels=np.argmin(distances,axis=1)
        new_centroids=[]
        for j in range(k):
            points=X[labels==j]
            if len(points)>0:
                mean=np.mean(points,axis=0)
                new_centroids.append(mean)
            else:
                new_centroids.append(centroids[j])
        new_centroids=np.array(new_centroids)
        if np.allclose(new_centroids,centroids):
          centroids=new_centroids
          break
        centroids=new_centroids
    return centroids,labels

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.35,random_state=1)
k=3
centroids,labels=kmeans(X,k)
plt.scatter(X[:,0],X[:,1],c=labels)
plt.scatter(centroids[:,0],centroids[:,1],marker='x',color='red')
plt.show()