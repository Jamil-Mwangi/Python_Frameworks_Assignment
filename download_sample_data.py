# download_sample_data.py
import pandas as pd
import os

def create_sample_data():
    """Create a sample dataset for testing"""
    print("Creating sample CORD-19 data for testing...")
    
    # Create sample data
    sample_data = {
        'title': [
            'COVID-19 Transmission Dynamics',
            'Vaccine Efficacy Study 2020',
            'SARS-CoV-2 Genome Analysis',
            'Pandemic Response Strategies',
            'Clinical Trial Results 2021',
            'Mask Effectiveness Research',
            'Treatment Protocols Development',
            'Economic Impact Analysis',
            'Remote Learning Challenges',
            'Healthcare System Strain'
        ],
        'abstract': [
            'Study of transmission patterns in urban areas during the pandemic',
            'Analysis of vaccine effectiveness across different age groups and demographics',
            'Genomic sequencing and variant identification of SARS-CoV-2 virus',
            'Comparative analysis of public health measures across countries',
            'Results from phase 3 clinical trials of new antiviral treatments',
            'Research on mask effectiveness in preventing viral transmission',
            'Development of standardized treatment protocols for COVID-19 patients',
            'Analysis of economic impacts of lockdown measures globally',
            'Study of challenges in remote learning during school closures',
            'Analysis of healthcare system capacity and strain during peaks'
        ],
        'publish_time': [
            '2020-03-15', '2020-08-20', '2021-01-10', '2020-11-05', '2021-03-22',
            '2020-06-18', '2020-09-30', '2021-02-14', '2020-12-08', '2021-04-05'
        ],
        'journal': [
            'Journal of Medical Research', 'Vaccine Journal', 'Nature Genetics',
            'Public Health Reviews', 'Clinical Medicine', 'Epidemiology Today',
            'Medical Protocols', 'Economic Analysis', 'Education Research',
            'Healthcare Management'
        ],
        'authors': [
            'Smith A, Johnson B', 'Brown C et al.', 'Lee D, Wang E',
            'Garcia F, Martinez G', 'Thompson H, Wilson I', 'Chen J, Kumar S',
            'Davis K, Roberts L', 'Miller M, White N', 'Taylor O, Harris P',
            'Anderson Q, Clark R'
        ],
        'source_x': [
            'PubMed', 'arXiv', 'bioRxiv', 'PubMed', 'medRxiv', 'PubMed',
            'arXiv', 'PubMed', 'arXiv', 'medRxiv'
        ]
    }
    
    df = pd.DataFrame(sample_data)
    df.to_csv('metadata.csv', index=False)
    print("✓ Sample metadata.csv created successfully!")
    print(f"Sample data shape: {df.shape}")
    print("\nSample data preview:")
    print(df.head())
    
    return df

if __name__ == "__main__":
    create_sample_data()