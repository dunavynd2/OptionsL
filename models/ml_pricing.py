import numpy as np
from sklearn.neural_network import MLPRegressor

def train_surrogate(X, y):
    model = MLPRegressor(hidden_layer_sizes=(64,64), activation='relu', max_iter=1000)
    model.fit(X, y)
    return model

def predict_surrogate(model, X_new):
    return model.predict(X_new)
