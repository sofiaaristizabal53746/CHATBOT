from sklearn.linear_model import LinearRegression
import numpy as np

X=np.array([[20,60,400],[25,70,500],[18,55,350],[30,80,600]])
y=np.array([100,150,90,200])
model=LinearRegression().fit(X,y)

def predecir_solar(t,h,r):
    return float(model.predict([[t,h,r]]))
