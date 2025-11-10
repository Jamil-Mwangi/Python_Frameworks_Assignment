# analysis_visualization.py
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud
from collections import Counter
import re

class CORD19Visualizer:
    def __init__(self, cleaned_df):
        self.df = cleaned_df
        self.setup_plot_style()
    
    def setup_plot_style(self):
        """Set up consistent plotting style"""
        plt.style.use('default')
        sns.set_palette("husl")
        plt.rcParams['figure.figsize'] = (10, 6)
        plt.rcParams['font.size'] = 12
    
    def plot_publications_over_time(self, save_path=None):
        """Plot number of publications over time"""
        if 'publication_year' not in self.df.columns:
            print("Publication year data not available")
            return None
        
        # Count publications by year
        year_counts = self.df['publication_year'].value_counts().sort_index()
        
        plt.figure(figsize=(12, 6))
        plt.bar(year_counts.index, year_counts.values, color='skyblue', alpha=0.7)
        plt.title('COVID-19 Research Publications Over Time', fontsize=16, fontweight='bold')
        plt.xlabel('Publication Year')
        plt.ylabel('Number of Publications')
        plt.grid(axis='y', alpha=0.3)
        
        # Add value labels on bars
        for i, v in enumerate(year_counts.values):
            plt.text(year_counts.index[i], v + max(year_counts.values)*0.01, str(v), 
                    ha='center', va='bottom')
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
        return plt.gcf()
    
    def plot_top_journals(self, top_n=10, save_path=None):
        """Plot top publishing journals"""
        if 'journal' not in self.df.columns:
            print("Journal data not available")
            return None
        
        # Get top journals
        journal_counts = self.df['journal'].value_counts().head(top_n)
        
        plt.figure(figsize=(12, 8))
        bars = plt.barh(range(len(journal_counts)), journal_counts.values)
        plt.yticks(range(len(journal_counts)), journal_counts.index)
        plt.title(f'Top {top_n} Journals Publishing COVID-19 Research', fontsize=16, fontweight='bold')
        plt.xlabel('Number of Publications')
        
        # Add value labels
        for i, v in enumerate(journal_counts.values):
            plt.text(v + max(journal_counts.values)*0.01, i, str(v), va='center')
        
        plt.gca().invert_yaxis()
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
        return plt.gcf()
    
    def generate_title_wordcloud(self, save_path=None):
        """Generate word cloud from paper titles"""
        if 'title' not in self.df.columns:
            print("Title data not available")
            return None
        
        # Combine all titles
        titles = ' '.join(self.df['title'].dropna().astype(str))
        
        # Clean the text
        titles_clean = re.sub(r'[^\w\s]', '', titles.lower())
        
        # Generate word cloud
        wordcloud = WordCloud(
            width=800, 
            height=400, 
            background_color='white',
            max_words=100,
            colormap='viridis'
        ).generate(titles_clean)
        
        plt.figure(figsize=(12, 6))
        plt.imshow(wordcloud, interpolation='bilinear')
        plt.title('Most Frequent Words in Paper Titles', fontsize=16, fontweight='bold')
        plt.axis('off')
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
        
        plt.show()
        return plt.gcf()

# Test the visualizer
if __name__ == "__main__":
    print("Visualization module loaded successfully!")