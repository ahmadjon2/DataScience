# compate rfc with nn
import pandas as pd
data = pd.read_csv("iris.csv")
print(data.info())

X = data[["sepal_length","sepal_width","petal_length","petal_width"]]
y = data["species"]
y = y.values.reshape(-1,1)
from sklearn.preprocessing import OneHotEncoder
ohe = OneHotEncoder(sparse_output=False)
y = ohe.fit_transform(y)

#checking for missing values
#from sklearn.preprocessing import LabelEncoder
#le = LabelEncoder()
#y = le.fit_transform(y)

from sklearn.model_selection import train_test_split
Xtrain,Xtest,Ytrain,Ytest = train_test_split(X,y,train_size=0.7,random_state=10)

#applying random forest classifier

from sklearn.ensemble import RandomForestClassifier
rfc = RandomForestClassifier()
rfc.fit(Xtrain,Ytrain)
Ytrainpredict = rfc.predict(Xtrain)
Ytestpredict = rfc.predict(Xtest)

from sklearn.metrics import classification_report,confusion_matrix
crtest = classification_report(Ytest,Ytestpredict)
crtrain = classification_report(Ytrain,Ytrainpredict)
print(crtest)
print(crtrain)
#neural network

from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense
sq = Sequential([
    Dense(16,activation="relu", input_shape = (4,)),
    Dense(16,activation="relu"),
    Dense(3,activation="softmax")
])
sq.compile(optimizer = "adam", loss = "categorical_crossentropy", metrics = ["accuracy"])
sq.fit(Xtrain,Ytrain,epochs = 50,batch_size = 5,validation_split = 0.1,verbose = 1)
#epoch is one whole pass through the training data
#batch size every time it goes through it repeats x amount of times
loss,accuracy = sq.evaluate(Xtest,Ytest,verbose = 0)
print(loss)
print(accuracy)