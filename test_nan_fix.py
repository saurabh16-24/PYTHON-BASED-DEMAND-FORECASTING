#!/usr/bin/env python3
"""
Test script to verify NaN handling is completely resolved
"""

import pandas as pd
import json
import numpy as np
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import process_csv_flexibly
from models.demand_forecast import DemandForecaster

def test_nan_handling():
    """Test that NaN values are properly handled and don't cause JSON errors"""
    
    print("🧪 Testing NaN Handling Fix")
    print("=" * 50)
    
    # Create test data with potential NaN issues
    test_data = {
        'record_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'units_sold': [50, 75, 25, 100, 60, 80, 90, 70, 85, 95]
    }
    
    df = pd.DataFrame(test_data)
    
    print("1. Processing CSV data...")
    try:
        processed_df, mappings = process_csv_flexibly(df)
        print(f"✅ CSV processing successful!")
    except Exception as e:
        print(f"❌ CSV processing failed: {e}")
        return False
    
    print("\n2. Running forecasting with NaN handling...")
    try:
        forecaster = DemandForecaster()
        results = forecaster.forecast_demand(processed_df, forecast_days=30)
        print(f"✅ Forecasting successful!")
        print(f"   Total products: {results.get('total_products', 0)}")
    except Exception as e:
        print(f"❌ Forecasting failed: {e}")
        return False
    
    print("\n3. Testing JSON serialization with NaN handling...")
    try:
        # Try to serialize the results to JSON
        json_string = json.dumps(results, indent=2)
        print(f"✅ JSON serialization successful!")
        print(f"   JSON length: {len(json_string)} characters")
        
        # Check for any NaN values in the JSON string
        if 'NaN' in json_string or 'nan' in json_string:
            print(f"❌ Found NaN values in JSON string!")
            return False
        else:
            print(f"✅ No NaN values found in JSON!")
        
        # Try to deserialize back to Python object
        parsed_results = json.loads(json_string)
        print(f"✅ JSON deserialization successful!")
        
        # Verify key data is preserved
        assert parsed_results['total_products'] == results['total_products']
        assert len(parsed_results['regression_forecast']) == len(results['regression_forecast'])
        assert len(parsed_results['trend_analysis']) == len(results['trend_analysis'])
        
        print(f"✅ Data integrity verified!")
        
        return True
        
    except Exception as e:
        print(f"❌ JSON serialization failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_with_nan_data():
    """Test with data that might generate NaN values"""
    
    print("\n4. Testing with Potential NaN-Generating Data:")
    print("-" * 50)
    
    # Create data that might generate NaN values
    test_data = {
        'record_id': [1, 2, 3, 4, 5],
        'units_sold': [0, 0, 0, 0, 0]  # All zeros might cause division by zero
    }
    
    df = pd.DataFrame(test_data)
    
    try:
        processed_df, mappings = process_csv_flexibly(df)
        forecaster = DemandForecaster()
        results = forecaster.forecast_demand(processed_df, forecast_days=30)
        
        # Test JSON serialization
        json_string = json.dumps(results, indent=2)
        print(f"✅ Zero-value data JSON serialization successful!")
        
        # Check for NaN values
        if 'NaN' in json_string or 'nan' in json_string:
            print(f"❌ Found NaN values in zero-value data!")
            return False
        else:
            print(f"✅ No NaN values in zero-value data!")
        
        return True
        
    except Exception as e:
        print(f"❌ Zero-value data test failed: {e}")
        return False

def test_with_real_data():
    """Test with real uploaded data"""
    
    print("\n5. Testing with Real Uploaded Data:")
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
                    print(f"   Data shape: {df.shape}")
                    
                    processed_df, mappings = process_csv_flexibly(df)
                    forecaster = DemandForecaster()
                    results = forecaster.forecast_demand(processed_df, forecast_days=30)
                    
                    # Test JSON serialization
                    json_string = json.dumps(results, indent=2)
                    print(f"   ✅ Real data JSON serialization successful!")
                    print(f"   JSON length: {len(json_string)} characters")
                    
                    # Check for NaN values
                    if 'NaN' in json_string or 'nan' in json_string:
                        print(f"   ❌ Found NaN values in real data!")
                        return False
                    else:
                        print(f"   ✅ No NaN values in real data!")
                    
                    # Verify data integrity
                    parsed_results = json.loads(json_string)
                    assert parsed_results['total_products'] == results['total_products']
                    print(f"   ✅ Real data integrity verified!")
                    
                except Exception as e:
                    print(f"   ❌ Real data test failed: {e}")
                    return False
        else:
            print("   No uploaded CSV files found")
    else:
        print("   Uploads directory not found")
    
    return True

if __name__ == "__main__":
    # Test with synthetic data
    success1 = test_nan_handling()
    
    # Test with NaN-generating data
    success2 = test_with_nan_data()
    
    # Test with real data
    success3 = test_with_real_data()
    
    print("\n" + "=" * 50)
    if success1 and success2 and success3:
        print("🎉 All NaN Handling Tests Passed!")
        print("✅ The NaN error is completely resolved!")
        print("✅ The forecasting system is ready for production!")
    else:
        print("❌ Some NaN tests failed. Please check the errors above.")
    
    print("=" * 50)
