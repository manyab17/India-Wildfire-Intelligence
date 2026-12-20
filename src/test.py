import pandas as pd
import numpy as np

def load_dataset(file_path):
    df = pd.read_csv(file_path)
    return df

print("India Wildfire Intelligence")