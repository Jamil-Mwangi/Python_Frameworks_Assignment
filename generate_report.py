# generate_report.py
"""
Generate HTML report for CORD-19 analysis
Alternative to Streamlit app
"""

from cord19_analysis import CORD19Analyzer
from data_cleaning import DataCleaner
from analysis_visualization import CORD19Visualizer
import pandas as pd
import matplotlib.pyplot as plt
import os
import base64
from io import BytesIO

def fig_to_base64(fig):
    """Convert matplotlib figure to base64 string for HTML"""
    buf = BytesIO()
    fig.savefig(buf, format='png', bbox_inches='tight', dpi=100)
    buf.seek(0)
    img_str = base64.b64encode(buf.read()).decode()
    buf.close()
    return img_str

def generate_html_report():
    """Generate comprehensive HTML report"""
    print("Generating HTML report...")
    
    # Run analysis
    analyzer = CORD19Analyzer('metadata.csv')
    if not analyzer.load_data():
        print("Error: Could not load metadata.csv")
        return
    
    cleaner = DataCleaner(analyzer.df)
    cleaned_df = cleaner.clean_data()
    visualizer = CORD19Visualizer(cleaned_df)
    
    # Generate visualizations
    fig1 = visualizer.plot_publications_over_time()
    fig2 = visualizer.plot_top_journals(10)
    fig3 = visualizer.generate_title_wordcloud()
    
    # Convert figures to base64
    img1 = fig_to_base64(fig1)
    img2 = fig_to_base64(fig2)
    img3 = fig_to_base64(fig3)
    
    # Basic statistics
    total_papers = len(cleaned_df)
    unique_journals = cleaned_df['journal'].nunique()
    year_range = f"{int(cleaned_df['publication_year'].min())} - {int(cleaned_df['publication_year'].max())}"
    
    # Create HTML content
    html_content = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <title>CORD-19 Data Analysis Report</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; }}
            .header {{ background: #2c3e50; color: white; padding: 20px; border-radius: 10px; }}
            .section {{ margin: 30px 0; padding: 20px; border: 1px solid #ddd; border-radius: 5px; }}
            .stats {{ display: flex; justify-content: space-around; margin: 20px 0; }}
            .stat-box {{ text-align: center; padding: 15px; background: #f8f9fa; border-radius: 5px; }}
            .visualization {{ text-align: center; margin: 20px 0; }}
            img {{ max-width: 100%; height: auto; border: 1px solid #ddd; }}
            table {{ width: 100%; border-collapse: collapse; margin: 20px 0; }}
            th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
            th {{ background-color: #f2f2f2; }}
        </style>
    </head>
    <body>
        <div class="header">
            <h1>📊 CORD-19 Research Dataset Analysis Report</h1>
            <p>Comprehensive analysis of COVID-19 research papers metadata</p>
        </div>
        
        <div class="section">
            <h2>📈 Executive Summary</h2>
            <div class="stats">
                <div class="stat-box">
                    <h3>{total_papers}</h3>
                    <p>Total Publications</p>
                </div>
                <div class="stat-box">
                    <h3>{unique_journals}</h3>
                    <p>Unique Journals</p>
                </div>
                <div class="stat-box">
                    <h3>{year_range}</h3>
                    <p>Publication Years</p>
                </div>
            </div>
        </div>
        
        <div class="section">
            <h2>📊 Publications Over Time</h2>
            <div class="visualization">
                <img src="data:image/png;base64,{img1}" alt="Publications Over Time">
            </div>
        </div>
        
        <div class="section">
            <h2>🏥 Top Publishing Journals</h2>
            <div class="visualization">
                <img src="data:image/png;base64,{img2}" alt="Top Journals">
            </div>
        </div>
        
        <div class="section">
            <h2>☁️ Word Cloud of Paper Titles</h2>
            <div class="visualization">
                <img src="data:image/png;base64,{img3}" alt="Word Cloud">
            </div>
        </div>
        
        <div class="section">
            <h2>📋 Data Quality Summary</h2>
            <table>
                <tr>
                    <th>Column</th>
                    <th>Completeness</th>
                    <th>Missing Values</th>
                </tr>
    """
    
    # Add data quality rows
    for col in ['title', 'abstract', 'journal', 'publish_time']:
        if col in cleaned_df.columns:
            complete_pct = (cleaned_df[col].notna().sum() / len(cleaned_df)) * 100
            missing_count = cleaned_df[col].isna().sum()
            html_content += f"""
                <tr>
                    <td>{col}</td>
                    <td>{complete_pct:.1f}%</td>
                    <td>{missing_count}</td>
                </tr>
            """
    
    html_content += """
            </table>
        </div>
        
        <div class="section">
            <h2>🔍 Sample Data</h2>
    """
    
    # Add sample data table
    sample_data = cleaned_df[['title', 'journal', 'publication_year', 'source_x']].head(10).to_html(index=False, classes='sample-table')
    html_content += sample_data
    
    html_content += """
        </div>
        
        <div class="section">
            <h2>📝 Analysis Details</h2>
            <p><strong>Dataset:</strong> CORD-19 Research Dataset Metadata</p>
            <p><strong>Analysis Date:</strong> """ + pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S") + """</p>
            <p><strong>Original Data Shape:</strong> """ + f"{analyzer.df.shape}" + """</p>
            <p><strong>Cleaned Data Shape:</strong> """ + f"{cleaned_df.shape}" + """</p>
        </div>
        
    </body>
    </html>
    """
    
    # Save HTML file
    with open('CORD19_Analysis_Report.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✓ HTML report generated: CORD19_Analysis_Report.html")
    
    # Close figures to free memory
    plt.close('all')

if __name__ == "__main__":
    generate_html_report()