"""
Example: Custom Analysis Template

This example shows how to:
- Use the data fetcher directly
- Perform custom calculations
- Create custom visualizations
"""

import sys
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from data_fetcher import CovidDataFetcher
from visualizer import CovidVisualizer


def analyze_peak_days():
    """Find and visualize peak infection days."""
    
    print("\n" + "=" * 60)
    print("PEAK INFECTION ANALYSIS")
    print("=" * 60)
    
    fetcher = CovidDataFetcher()
    visualizer = CovidVisualizer()
    
    # Get data for multiple countries
    countries = ['United States', 'India', 'Brazil', 'United Kingdom', 'Italy']
    
    print("\n[Finding Peak Infection Days]")
    
    for country in countries:
        try:
            data = fetcher.get_country_data(country, "confirmed")
            
            # Calculate daily new cases
            data['new_cases'] = data['count'].diff().fillna(0)
            
            # Find peak
            peak_idx = data['new_cases'].idxmax()
            peak_day = data.loc[peak_idx, 'date']
            peak_cases = int(data.loc[peak_idx, 'new_cases'])
            
            print(f"  {country}:")
            print(f"    Peak: {peak_day.strftime('%Y-%m-%d')}")
            print(f"    Daily cases: {peak_cases:,}")
            
        except Exception as e:
            print(f"  {country}: Error - {e}")


def analyze_doubling_time():
    """Analyze how fast cases were doubling."""
    
    print("\n" + "=" * 60)
    print("CASE DOUBLING TIME ANALYSIS")
    print("=" * 60)
    
    fetcher = CovidDataFetcher()
    
    countries = ['United States', 'India', 'Brazil']
    
    print("\n[Case Doubling Times (Early Pandemic)]")
    
    for country in countries:
        try:
            data = fetcher.get_country_data(country, "confirmed")
            
            # Find when cases reached 100
            cases_100 = data[data['count'] >= 100]
            if len(cases_100) > 0:
                start_date = cases_100.iloc[0]['date']
                
                # Find when it reached 200
                cases_200 = data[data['count'] >= 200]
                if len(cases_200) > 0:
                    end_date = cases_200.iloc[0]['date']
                    doubling_time = (end_date - start_date).days
                    
                    print(f"  {country}: {doubling_time} days to double from 100→200 cases")
        
        except Exception as e:
            print(f"  {country}: Error - {e}")


def analyze_case_fatality_rate():
    """Analyze case fatality rates over time."""
    
    print("\n" + "=" * 60)
    print("CASE FATALITY RATE ANALYSIS")
    print("=" * 60)
    
    fetcher = CovidDataFetcher()
    visualizer = CovidVisualizer()
    
    countries = ['United States', 'United Kingdom', 'Italy', 'Spain']
    
    print("\n[Case Fatality Rates (CFR)]")
    
    datasets = {}
    
    for country in countries:
        try:
            cases = fetcher.get_country_data(country, "confirmed")
            deaths = fetcher.get_country_data(country, "deaths")
            
            # Calculate CFR over time
            cfr_data = cases.copy()
            cfr_data['cfr'] = (deaths['count'] / cases['count'] * 100).fillna(0)
            
            # Only consider when there are sufficient cases
            cfr_data = cfr_data[cases['count'] >= 1000]
            
            if len(cfr_data) > 0:
                latest_cfr = cfr_data.iloc[-1]['cfr']
                print(f"  {country}: {latest_cfr:.2f}%")
                datasets[country] = cfr_data
        
        except Exception as e:
            print(f"  {country}: Error - {e}")
    
    # Plot CFR comparison if we have data
    if len(datasets) > 2:
        print("\nGenerating CFR comparison chart...")
        visualizer.plot_comparison(
            datasets,
            title="Case Fatality Rate Over Time",
            save_path="output/cfr_comparison.png"
        )


def analyze_our_world_in_data():
    """Analyze comprehensive data from Our World in Data."""
    
    print("\n" + "=" * 60)
    print("OUR WORLD IN DATA ANALYSIS")
    print("=" * 60)
    
    fetcher = CovidDataFetcher()
    
    try:
        df = fetcher.fetch_our_world_in_data()
        
        print(f"\nDataset Overview:")
        print(f"  Total records: {len(df):,}")
        print(f"  Countries/regions: {df['location'].nunique()}")
        print(f"  Date range: {df['date'].min()} to {df['date'].max()}")
        
        # Available metrics
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        print(f"\n  Available metrics:")
        for col in numeric_cols[:10]:
            print(f"    - {col}")
        
        # Get USA data
        print("\n[USA Data (Our World in Data)]")
        usa = fetcher.get_owid_country_data("United States")
        
        print(f"  Records: {len(usa)}")
        print(f"  Date range: {usa['date'].min()} to {usa['date'].max()}")
        print(f"  Latest cases: {int(usa['total_cases'].iloc[-1]):,}")
        print(f"  Latest deaths: {int(usa['total_deaths'].iloc[-1]):,}")
        
        # Check for testing data
        if 'total_tests' in usa.columns:
            tests = usa['total_tests'].dropna()
            if len(tests) > 0:
                print(f"  Latest tests: {int(tests.iloc[-1]):,}")
        
    except Exception as e:
        print(f"Error: {e}")


def main():
    """Run all custom analyses."""
    
    print("\n" + "=" * 70)
    print("CUSTOM COVID-19 ANALYSIS EXAMPLES")
    print("=" * 70)
    
    # Run analyses
    analyze_peak_days()
    analyze_doubling_time()
    analyze_case_fatality_rate()
    analyze_our_world_in_data()
    
    print("\n" + "=" * 70)
    print("✓ Custom analysis complete!")
    print("=" * 70)


if __name__ == "__main__":
    main()
