"""
Analytics Module
Calculates conversion metrics and funnel analysis
"""

import pandas as pd
import numpy as np


class FunnelAnalytics:
    """Calculate funnel metrics and conversion analytics"""

    def __init__(self, df):
        self.df = df

    def get_overall_metrics(self):
        """Calculate overall funnel metrics"""
        total = len(self.df)
        conversions = self.df['converted'].sum()
        conversion_rate = (conversions / total * 100) if total > 0 else 0
        dropoff = total - conversions
        dropoff_rate = (dropoff / total * 100) if total > 0 else 0

        return {
            'total_contacts': total,
            'conversions': int(conversions),
            'conversion_rate': round(conversion_rate, 1),
            'dropoff': int(dropoff),
            'dropoff_rate': round(dropoff_rate, 1)
        }

    def get_contact_method_analysis(self):
        """Analyze conversion by contact method"""
        result = self.df.groupby('contact').agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        return result

    def get_campaign_touches_analysis(self):
        """Analyze conversion by number of campaign contacts"""
        df_capped = self.df.copy()
        df_capped['campaign_capped'] = df_capped['campaign'].clip(upper=10)
        result = df_capped.groupby('campaign_capped').agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        result.columns = ['campaign_touches', 'total', 'conversions', 'conversion_rate']
        return result

    def get_age_group_analysis(self):
        """Analyze conversion by age group"""
        if 'age_group' not in self.df.columns:
            return pd.DataFrame()
        result = self.df.groupby('age_group', observed=True).agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        return result

    def get_education_analysis(self):
        """Analyze conversion by education level"""
        result = self.df.groupby('education').agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        return result.sort_values('conversion_rate', ascending=False)

    def get_job_analysis(self):
        """Analyze conversion by job type"""
        result = self.df.groupby('job').agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        return result.sort_values('conversion_rate', ascending=False)

    def get_duration_analysis(self):
        """Analyze conversion by call duration"""
        if 'duration_group' not in self.df.columns:
            return pd.DataFrame()
        result = self.df.groupby('duration_group', observed=True).agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        return result

    def get_month_analysis(self):
        """Analyze conversion by month"""
        month_order = ['jan', 'feb', 'mar', 'apr', 'may', 'jun',
                       'jul', 'aug', 'sep', 'oct', 'nov', 'dec']
        result = self.df.groupby('month').agg(
            total=('converted', 'count'),
            conversions=('converted', 'sum')
        ).reset_index()
        result['conversion_rate'] = (result['conversions'] / result['total'] * 100).round(1)
        result['month'] = pd.Categorical(result['month'], categories=month_order, ordered=True)
        return result.sort_values('month')
