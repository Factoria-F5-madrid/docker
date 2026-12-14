import os
import pickle
import numpy as np
import warnings

# Suprimir advertencias relacionadas con las características no válidas
warnings.filterwarnings("ignore", message="X does not have valid feature names")

# Load the saved model
with open('linear_regression_model.pkl', 'rb') as file:
    loaded_model = pickle.load(file)

# Reshape the input to a 2D array (needed by the model)
study_hours = float(os.getenv("STUDY_HOURS", "7.0"))
new_data = np.array([[study_hours]])

# Predict the score using the loaded model
predicted_score = loaded_model.predict(new_data)
print(f'Predicted Score: {predicted_score[0]}')

