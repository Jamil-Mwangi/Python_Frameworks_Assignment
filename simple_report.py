# simple_report.py
"""
Simple text-based report for CORD-19 analysis
"""

from cord19_analysis import CORD19Analyzer
from data_cleaning import DataCleaner
import pandas as pd
from datetime import datetime

def generate_text_report():
    """Generate a simple text report"""
    print("Generating CORD-19 Analysis Report...")
    print("=" * 50)
    
    # Run analysis
    analyzer = CORD19Analyzer('metadata.csv')
    if not analyzer.load_data():
        print("Error: Could not load metadata.csv")
        return
    
    cleaner = DataCleaner(analyzer.df)
    cleaned_df = cleaner.clean_data()
    
    # Generate report content
    report = []
    report.append("CORD-19 RESEARCH DATASET ANALYSIS REPORT")
    report.append("=" * 50)
    report.append(f"Generated on: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    report.append("")
    
    # Basic statistics
    report.append("EXECUTIVE SUMMARY")
    report.append("-" * 30)
    report.append(f"Total Publications: {len(cleaned_df)}")
    
    if 'journal' in cleaned_df.columns:
        report.append(f"Unique Journals: {cleaned_df['journal'].nunique()}")
    
    if 'publication_year' in cleaned_df.columns:
        report.append(f"Publication Years: {int(cleaned_df['publication_year'].min())} - {int(cleaned_df['publication_year'].max())}")
    
    report.append("")
    
    # Publication years
    if 'publication_year' in cleaned_df.columns:
        report.append("PUBLICATIONS BY YEAR")
        report.append("-" * 30)
        year_counts = cleaned_df['publication_year'].value_counts().sort_index()
        for year, count in year_counts.items():
            report.append(f"  {year}: {count} papers")
        report.append("")
    
    # Top journals
    if 'journal' in cleaned_df.columns:
        report.append("TOP 10 JOURNALS")
        report.append("-" * 30)
        top_journals = cleaned_df['journal'].value_counts().head(10)
        for journal, count in top_journals.items():
            report.append(f"  {journal}: {count} papers")
        report.append("")
    
    # Data quality
    report.append("DATA QUALITY SUMMARY")
    report.append("-" * 30)
    for col in ['title', 'abstract', 'journal', 'publish_time']:
        if col in cleaned_df.columns:
            complete_pct = (cleaned_df[col].notna().sum() / len(cleaned_df)) * 100
            missing_count = cleaned_df[col].isna().sum()
            report.append(f"  {col}: {complete_pct:.1f}% complete ({missing_count} missing)")
    
    report.append("")
    report.append("SAMPLE DATA (First 5 rows)")
    report.append("-" * 30)
    
    # Sample data
    sample_cols = [col for col in ['title', 'journal', 'publication_year', 'source_x'] if col in cleaned_df.columns]
    if sample_cols:
        sample_data = cleaned_df[sample_cols].head()
        for _, row in sample_data.iterrows():
            report.append(f"  Title: {row.get('title', 'N/A')}")
            report.append(f"  Journal: {row.get('journal', 'N/A')}")
            if 'publication_year' in row:
                report.append(f"  Year: {row['publication_year']}")
            report.append("")
    
    report.append("=" * 50)
    report.append("Report generated successfully!")
    
    # Save to file
    with open('CORD19_Analysis_Report.txt', 'w', encoding='utf-8') as f:
        f.write('\n'.join(report))
    
    # Also print to console
    print('\n'.join(report))
    print("\n✓ Text report saved as: CORD19_Analysis_Report.txt")

if __name__ == "__main__":
    generate_text_report()