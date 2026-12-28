import os
import tensorflow as tf
from tensorflow.keras.models import model_from_json

class GenerateModel:
    """
        For Getting the Model Architecture and Loading the Weights
    """

    def __init__(self, random_state=9):
        self.random_state = random_state

    def prelim_model(self):
        # Resolve next to this file so the model loads from any working directory
        model_dir = os.path.dirname(os.path.abspath(__file__))
        model_structure = os.path.join(model_dir, 'Model-18-3.json')
        model_weights = os.path.join(model_dir, 'Model-18-3.h5')

        with open(model_structure, 'r') as f:
            model = model_from_json(f.read())
        model.load_weights(model_weights)
        return model
