# cord19_analysis.py
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime
import re
from collections import Counter
import warnings
warnings.filterwarnings('ignore')

print("✓ CORD-19 Analysis module loaded successfully!")

class CORD19Analyzer:
    def __init__(self, file_path):
        """Initialize the analyzer with the dataset path"""
        self.file_path = file_path
        self.df = None
        self.cleaned_df = None
        
    def load_data(self):
        """Load the metadata CSV file"""
        try:
            self.df = pd.read_csv(self.file_path)
            print(f"✓ Dataset loaded successfully: {self.df.shape[0]} rows, {self.df.shape[1]} columns")
            return True
        except Exception as e:
            print(f"✗ Error loading data: {e}")
            return False
    
    def basic_exploration(self):
        """Perform basic data exploration"""
        if self.df is None:
            print("Please load data first")
            return
        
        print("\n=== BASIC DATA EXPLORATION ===")
        print(f"Dataset shape: {self.df.shape}")
        
        print("\nFirst 3 rows:")
        print(self.df.head(3))
        
        print("\nData types:")
        print(self.df.dtypes)
        
        print("\nMissing values in key columns:")
        key_columns = ['title', 'abstract', 'publish_time', 'journal', 'authors']
        missing_data = {}
        for col in key_columns:
            if col in self.df.columns:
                missing_count = self.df[col].isnull().sum()
                missing_pct = (missing_count / len(self.df)) * 100
                missing_data[col] = missing_pct
                print(f"{col}: {missing_count} missing ({missing_pct:.2f}%)")
        
        return missing_data

# Test the module
if __name__ == "__main__":
    print("Testing CORD-19 Analysis module...")
    analyzer = CORD19Analyzer('metadata.csv')
    print("✓ Module created successfully!")