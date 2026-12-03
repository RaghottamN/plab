from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
import numpy as np
from sklearn.metrics import confusion_matrix,classification_report
iris=load_iris()
X=iris.data
y=iris.target
class_names=iris.target_names
def train(X,y):
  model={}
  for c in np.unique(y):
    data=X[y==c]
    prior=len(data)/len(X)
    mean=np.mean(data,axis=0)
    var=np.var(data,axis=0) + 1e-9
    model[c]=[prior,mean,var]
  return model

def predict(X,model):
  predictions=[]
  for x in X:
    probs=[]
    for m in model:
      prior,mean,var=model[m]
      p=np.log(prior)
      p+=(-0.5*np.sum(np.log(2*np.pi*var) + (x-mean)**2/var))
      probs.append(p)
    idx=np.argmax(probs)
    pred_label=list(model.keys())[idx]
    predictions.append(pred_label)
  return np.array(predictions)
  
    
X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.3,random_state=1)
model=train(X_train,y_train)
y_pred=predict(X_test,model)
accuracy=np.mean(y_pred==y_test)
print(accuracy)




