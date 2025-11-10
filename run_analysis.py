# run_analysis.py
"""
CORD-19 Data Analysis Pipeline
Complete analysis script for the CORD-19 dataset
"""

from cord19_analysis import CORD19Analyzer
from data_cleaning import DataCleaner
from analysis_visualization import CORD19Visualizer
import matplotlib.pyplot as plt
import os

def main():
    print("Starting CORD-19 Analysis Pipeline...")
    
    # Create output directory
    os.makedirs('output', exist_ok=True)
    
    # Step 1: Load data
    print("\n1. Loading data...")
    analyzer = CORD19Analyzer('metadata.csv')
    if not analyzer.load_data():
        print("Please make sure metadata.csv is in the project directory")
        print("You can create sample data by running: python download_sample_data.py")
        return
    
    # Step 2: Basic exploration
    print("\n2. Basic exploration...")
    missing_data = analyzer.basic_exploration()
    
    # Step 3: Data cleaning
    print("\n3. Cleaning data...")
    cleaner = DataCleaner(analyzer.df)
    cleaned_df = cleaner.clean_data()
    
    # Step 4: Basic analysis
    print("\n4. Basic analysis...")
    
    # Publication years
    if 'publication_year' in cleaned_df.columns:
        year_counts = cleaned_df['publication_year'].value_counts().sort_index()
        print(f"\nPublications by year:")
        for year, count in year_counts.items():
            print(f"  {year}: {count} papers")
    
    # Top journals
    if 'journal' in cleaned_df.columns:
        top_journals = cleaned_df['journal'].value_counts().head(10)
        print(f"\nTop 10 journals:")
        for journal, count in top_journals.items():
            print(f"  {journal}: {count} papers")
    
    # Step 5: Visualizations
    print("\n5. Creating visualizations...")
    visualizer = CORD19Visualizer(cleaned_df)
    
    # Create plots
    print("Creating publications over time plot...")
    visualizer.plot_publications_over_time('output/publications_over_time.png')
    
    print("Creating top journals plot...")
    visualizer.plot_top_journals(10, 'output/top_journals.png')
    
    print("Creating word cloud...")
    visualizer.generate_title_wordcloud('output/wordcloud.png')
    
    print(f"\nAnalysis complete!")
    print(f"Original data: {analyzer.df.shape}")
    print(f"Cleaned data: {cleaned_df.shape}")
    print(f"Visualizations saved to 'output' folder")

if __name__ == "__main__":
    main()