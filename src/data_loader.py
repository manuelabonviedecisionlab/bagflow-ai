import pandas as pd
import streamlit as st
import os

@st.cache_data
def load_bagflow_data(file_path="data/bagflow_dataset.csv"):
    """
    Loads the bagflow dataset from the given path.
    Falls back to trying relative to the project directory if needed.
    """
    if not os.path.exists(file_path):
        # Try finding it relative to the current file
        current_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        alt_path = os.path.join(current_dir, "data", "bagflow_dataset.csv")
        if os.path.exists(alt_path):
            file_path = alt_path
        else:
            raise FileNotFoundError(f"Dataset not found at {file_path} or {alt_path}")
            
    df = pd.read_csv(file_path)
    return df
