"""
Data Processor Module
Handles loading, cleaning, and transforming bank marketing data
"""

import pandas as pd
import numpy as np
from pathlib import Path


class BankMarketingDataProcessor:
    """Process and prepare bank marketing data for analysis"""

    def __init__(self, data_path):
        self.data_path = data_path
        self.df = None
        self.original_df = None

    def load_data(self):
        """Load CSV data from file"""
        self.df = pd.read_csv(self.data_path, sep=';')
        self.original_df = self.df.copy()
        # Convert target column to numeric
        self.df['converted'] = (self.df['y'] == 'yes').astype(int)
        return self.df

    def get_basic_stats(self):
        """Return basic dataset statistics"""
        return {
            'total_records': len(self.df),
            'total_columns': len(self.df.columns),
            'missing_values': self.df.isnull().sum().sum(),
            'conversion_rate': self.df['converted'].mean() * 100
        }

    def create_age_groups(self):
        """Create age group categories"""
        self.df['age_group'] = pd.cut(
            self.df['age'],
            bins=[0, 25, 35, 45, 55, 100],
            labels=['<25', '25-35', '35-45', '45-55', '55+']
        )
        return self.df

    def create_duration_groups(self):
        """Create call duration categories"""
        self.df['duration_group'] = pd.cut(
            self.df['duration'],
            bins=[0, 60, 180, 300, 600, 99999],
            labels=['<1min', '1-3min', '3-5min', '5-10min', '10min+']
        )
        return self.df

    def prepare_for_analysis(self):
        """Full preparation pipeline"""
        self.create_age_groups()
        self.create_duration_groups()
        return self.df

    def get_filtered_data(self, contact_type=None, age_min=None,
                          age_max=None, education=None, job=None):
        """Filter data based on multiple criteria"""
        filtered = self.df.copy()

        if contact_type:
            filtered = filtered[filtered['contact'] == contact_type]

        if age_min:
            filtered = filtered[filtered['age'] >= age_min]

        if age_max:
            filtered = filtered[filtered['age'] <= age_max]

        if education and len(education) > 0:
            filtered = filtered[filtered['education'].isin(education)]

        if job and len(job) > 0:
            filtered = filtered[filtered['job'].isin(job)]

        return filtered
