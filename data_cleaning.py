# data_cleaning.py
import pandas as pd
import numpy as np
from datetime import datetime

class DataCleaner:
    def __init__(self, df):
        self.df = df
        self.cleaned_df = None
    
    def clean_data(self):
        """Perform comprehensive data cleaning"""
        print("Starting data cleaning process...")
        
        # Create a copy for cleaning
        self.cleaned_df = self.df.copy()
        
        # Handle publication dates
        self._clean_dates()
        
        # Handle missing values
        self._handle_missing_values()
        
        # Create new features
        self._create_features()
        
        print(f"Cleaning complete. Final shape: {self.cleaned_df.shape}")
        return self.cleaned_df
    
    def _clean_dates(self):
        """Clean and convert date columns"""
        if 'publish_time' in self.cleaned_df.columns:
            # Convert to datetime, handling errors
            self.cleaned_df['publish_time'] = pd.to_datetime(
                self.cleaned_df['publish_time'], errors='coerce'
            )
            
            # Extract year
            self.cleaned_df['publication_year'] = self.cleaned_df['publish_time'].dt.year
            
            # Fill missing years with mode
            if self.cleaned_df['publication_year'].notna().any():
                mode_year = self.cleaned_df['publication_year'].mode()[0]
                self.cleaned_df['publication_year'] = self.cleaned_df['publication_year'].fillna(mode_year)
    
    def _handle_missing_values(self):
        """Handle missing values in key columns"""
        # For title - we can't impute, so we'll keep track of missing ones
        self.cleaned_df['has_title'] = self.cleaned_df['title'].notna()
        
        # For abstract - create a flag
        self.cleaned_df['has_abstract'] = self.cleaned_df['abstract'].notna()
        
        # For journal - fill with 'Unknown'
        if 'journal' in self.cleaned_df.columns:
            self.cleaned_df['journal'] = self.cleaned_df['journal'].fillna('Unknown Journal')
        
        # Drop rows where both title and abstract are missing (if too many missing)
        initial_shape = self.cleaned_df.shape[0]
        self.cleaned_df = self.cleaned_df[
            self.cleaned_df['has_title'] | self.cleaned_df['has_abstract']
        ]
        print(f"Removed {initial_shape - self.cleaned_df.shape[0]} rows with both title and abstract missing")
    
    def _create_features(self):
        """Create new features for analysis"""
        # Abstract word count
        if 'abstract' in self.cleaned_df.columns:
            self.cleaned_df['abstract_word_count'] = self.cleaned_df['abstract'].apply(
                lambda x: len(str(x).split()) if pd.notna(x) else 0
            )
        
        # Title word count
        if 'title' in self.cleaned_df.columns:
            self.cleaned_df['title_word_count'] = self.cleaned_df['title'].apply(
                lambda x: len(str(x).split()) if pd.notna(x) else 0
            )
        
        # Paper source type (simplified)
        if 'source_x' in self.cleaned_df.columns:
            self.cleaned_df['source_type'] = self.cleaned_df['source_x'].fillna('Unknown')

# Test the cleaner
if __name__ == "__main__":
    print("Data cleaning module loaded successfully!")