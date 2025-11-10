# app.py
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import sys
import os

# Add current directory to path to import our modules
sys.path.append(os.path.dirname(__file__))

try:
    from cord19_analysis import CORD19Analyzer
    from data_cleaning import DataCleaner
    
    # Set page configuration
    st.set_page_config(
        page_title="CORD-19 Data Explorer",
        page_icon="📊",
        layout="wide"
    )
    
    def main():
        st.title("📊 CORD-19 Research Dataset Explorer")
        st.markdown("""
        This interactive application explores the COVID-19 Open Research Dataset (CORD-19), 
        containing metadata about research papers related to COVID-19.
        """)
        
        # File upload
        st.sidebar.title("Controls")
        uploaded_file = st.sidebar.file_uploader(
            "Upload metadata.csv", 
            type=['csv'],
            help="Upload the metadata.csv file from CORD-19 dataset"
        )
        
        if uploaded_file is not None:
            try:
                # Load data
                @st.cache_data
                def load_data(file):
                    return pd.read_csv(file)
                
                df = load_data(uploaded_file)
                
                # Data cleaning
                @st.cache_data
                def clean_data(dataframe):
                    cleaner = DataCleaner(dataframe)
                    return cleaner.clean_data()
                
                cleaned_df = clean_data(df)
                
                # Display basic info
                st.sidebar.success(f"Data loaded: {cleaned_df.shape[0]:,} rows, {cleaned_df.shape[1]} columns")
                
                # Tabs for different views
                tab1, tab2, tab3 = st.tabs(["📈 Overview", "📊 Data Sample", "📋 Statistics"])
                
                with tab1:
                    st.header("Dataset Overview")
                    
                    col1, col2, col3 = st.columns(3)
                    
                    with col1:
                        st.metric("Total Publications", f"{len(cleaned_df):,}")
                    
                    with col2:
                        if 'journal' in cleaned_df.columns:
                            unique_journals = cleaned_df['journal'].nunique()
                            st.metric("Unique Journals", f"{unique_journals:,}")
                    
                    with col3:
                        if 'publication_year' in cleaned_df.columns:
                            years_range = f"{int(cleaned_df['publication_year'].min())} - {int(cleaned_df['publication_year'].max())}"
                            st.metric("Publication Years", years_range)
                    
                    # Quick visualizations
                    st.subheader("Basic Visualizations")
                    
                    if 'publication_year' in cleaned_df.columns:
                        col1, col2 = st.columns(2)
                        
                        with col1:
                            st.write("Publications Over Time")
                            year_counts = cleaned_df['publication_year'].value_counts().sort_index()
                            fig, ax = plt.subplots(figsize=(10, 6))
                            ax.bar(year_counts.index, year_counts.values, color='skyblue', alpha=0.7)
                            ax.set_title('Publications by Year')
                            ax.set_xlabel('Year')
                            ax.set_ylabel('Number of Publications')
                            st.pyplot(fig)
                        
                        with col2:
                            if 'journal' in cleaned_df.columns:
                                st.write("Top Journals")
                                top_journals = cleaned_df['journal'].value_counts().head(10)
                                fig, ax = plt.subplots(figsize=(10, 6))
                                ax.barh(range(len(top_journals)), top_journals.values)
                                ax.set_yticks(range(len(top_journals)))
                                ax.set_yticklabels(top_journals.index)
                                ax.set_title('Top 10 Journals')
                                ax.set_xlabel('Number of Publications')
                                st.pyplot(fig)
                
                with tab2:
                    st.header("Data Sample")
                    
                    sample_size = st.slider(
                        "Number of rows to display",
                        min_value=5,
                        max_value=50,
                        value=10
                    )
                    
                    # Column selector
                    available_columns = [col for col in cleaned_df.columns if col not in ['abstract', 'authors']]
                    selected_columns = st.multiselect(
                        "Select columns to display",
                        options=available_columns,
                        default=['title', 'journal', 'publication_year', 'source_x']
                    )
                    
                    if selected_columns:
                        st.dataframe(
                            cleaned_df[selected_columns].head(sample_size),
                            use_container_width=True
                        )
                
                with tab3:
                    st.header("Detailed Statistics")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("Data Quality Summary")
                        
                        # Calculate data completeness
                        completeness_data = []
                        for col in ['title', 'abstract', 'journal', 'publish_time']:
                            if col in cleaned_df.columns:
                                complete_pct = (cleaned_df[col].notna().sum() / len(cleaned_df)) * 100
                                completeness_data.append({
                                    'Column': col,
                                    'Completeness (%)': f"{complete_pct:.1f}%",
                                    'Missing': cleaned_df[col].isna().sum()
                                })
                        
                        if completeness_data:
                            st.table(pd.DataFrame(completeness_data))
                    
                    with col2:
                        st.subheader("Text Statistics")
                        
                        if 'abstract_word_count' in cleaned_df.columns:
                            text_stats = {
                                'Metric': [
                                    'Average Abstract Length (words)',
                                    'Average Title Length (words)',
                                    'Papers with Abstracts',
                                    'Papers with Titles'
                                ],
                                'Value': [
                                    f"{cleaned_df['abstract_word_count'].mean():.1f}",
                                    f"{cleaned_df['title_word_count'].mean():.1f}",
                                    f"{cleaned_df['has_abstract'].sum():,}",
                                    f"{cleaned_df['has_title'].sum():,}"
                                ]
                            }
                            st.table(pd.DataFrame(text_stats))
            
            except Exception as e:
                st.error(f"Error processing the file: {str(e)}")
        
        else:
            st.info("👆 Please upload the 'metadata.csv' file to begin analysis.")
            
            st.markdown("""
            ### How to get the data:
            
            1. Visit the [CORD-19 dataset on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)
            2. Download the dataset (you only need the `metadata.csv` file)
            3. Upload the file using the sidebar control
            
            ### About this app:
            This application provides:
            - 📈 **Interactive visualizations** of publication trends
            - 📊 **Journal analysis** and data exploration
            - 🔍 **Data exploration** with filtering options
            - 📋 **Quality metrics** and statistics
            """)
    
    if __name__ == "__main__":
        main()

except ImportError as e:
    st.error(f"Missing dependencies: {e}")
    st.info("Please install the required packages: pip install streamlit pandas matplotlib seaborn")