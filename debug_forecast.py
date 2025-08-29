#!/usr/bin/env python3
"""
Debug script to test the forecasting functionality
"""

import pandas as pd
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import process_csv_flexibly
from models.demand_forecast import DemandForecaster

def test_forecasting():
    """Test the forecasting functionality"""
    
    print("🧪 Testing Forecasting Functionality")
    print("=" * 50)
    
    # Create test data
    test_data = {
        'record_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'units_sold': [50, 75, 25, 100, 60, 80, 90, 70, 85, 95]
    }
    
    df = pd.DataFrame(test_data)
    
    print("1. Testing CSV Processing:")
    print("-" * 30)
    try:
        processed_df, mappings = process_csv_flexibly(df)
        print(f"✅ CSV processing successful!")
        print(f"   Mappings: {mappings}")
        print(f"   Processed data shape: {processed_df.shape}")
        print(f"   Sample data:")
        print(processed_df.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ CSV processing failed: {e}")
        return
    
    print("\n2. Testing Forecasting Model:")
    print("-" * 30)
    try:
        forecaster = DemandForecaster()
        results = forecaster.forecast_demand(processed_df, forecast_days=30)
        
        print(f"✅ Forecasting successful!")
        print(f"   Total products: {results.get('total_products', 0)}")
        print(f"   Forecast days: {results.get('forecast_days', 0)}")
        print(f"   Date range: {results.get('date_range', {})}")
        
        # Check regression forecast
        regression_data = results.get('regression_forecast', {})
        print(f"   Regression forecast products: {len(regression_data)}")
        if regression_data:
            first_product = list(regression_data.keys())[0]
            print(f"   First product ({first_product}) predictions: {len(regression_data[first_product].get('predictions', []))}")
        
        # Check trend analysis
        trend_data = results.get('trend_analysis', {})
        print(f"   Trend analysis products: {len(trend_data)}")
        if trend_data:
            first_product = list(trend_data.keys())[0]
            print(f"   First product trend: {trend_data[first_product]}")
        
        # Check for errors
        if 'error' in results:
            print(f"   ⚠️  Error in results: {results['error']}")
        
        return results
        
    except Exception as e:
        print(f"❌ Forecasting failed: {e}")
        import traceback
        traceback.print_exc()
        return None

def test_with_real_data():
    """Test with the actual uploaded data"""
    
    print("\n3. Testing with Real Uploaded Data:")
    print("-" * 40)
    
    # Check if there are any uploaded files
    uploads_dir = "uploads"
    if os.path.exists(uploads_dir):
        csv_files = [f for f in os.listdir(uploads_dir) if f.endswith('.csv')]
        if csv_files:
            print(f"   Found {len(csv_files)} uploaded files")
            for file in csv_files[:1]:  # Test with first file
                filepath = os.path.join(uploads_dir, file)
                try:
                    df = pd.read_csv(filepath)
                    print(f"   Testing file: {file}")
                    print(f"   Original columns: {list(df.columns)}")
                    print(f"   Data shape: {df.shape}")
                    
                    processed_df, mappings = process_csv_flexibly(df)
                    print(f"   Processed shape: {processed_df.shape}")
                    
                    forecaster = DemandForecaster()
                    results = forecaster.forecast_demand(processed_df, forecast_days=30)
                    
                    print(f"   ✅ Real data forecasting successful!")
                    print(f"   Total products: {results.get('total_products', 0)}")
                    print(f"   Regression products: {len(results.get('regression_forecast', {}))}")
                    print(f"   Trend products: {len(results.get('trend_analysis', {}))}")
                    
                except Exception as e:
                    print(f"   ❌ Real data test failed: {e}")
        else:
            print("   No uploaded CSV files found")
    else:
        print("   Uploads directory not found")

if __name__ == "__main__":
    # Test with synthetic data
    results = test_forecasting()
    
    # Test with real data
    test_with_real_data()
    
    print("\n" + "=" * 50)
    print("🎉 Debug Test Complete!")
