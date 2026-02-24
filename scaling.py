from sklearn.preprocessing import StandardScaler
import numpy as np
x= np.array([[1,2],[3,4],[5,6]])
scaler=StandardScaler()
x_scaled= scaler.fit_transform(x)
print(x_scaled)