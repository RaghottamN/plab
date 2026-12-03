from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.metrics import confusion_matrix,classification_report
iris=load_iris()
X=iris.data
y=iris.target
class_names=iris.target_names
def knn(X_train,y_train,X_test,k):
  predictions=[]
  for x in X_test:
    distances=[]
    for train_point in X_train:
      distance=np.linalg.norm(x-train_point)
      distances.append(distance)
    indexes=np.argsort(distances)[:k]
    labels=y_train[indexes]
    values,counts=np.unique(labels,return_counts=True)
    predicted_label=values[np.argmax(counts)]
    predictions.append(predicted_label)
  return np.array(predictions)
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.3,random_state=1)
k=3
y_pred=knn(X_train,y_train,X_test,k)
accuracy=np.mean(y_pred==y_test)
print(accuracy)
print(confusion_matrix(y_pred,y_test))
print(classification_report(y_pred,y_test))



