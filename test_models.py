#!/usr/bin/env python3
"""
Test script for AI Demand Forecasting and Dynamic Pricing models
"""

import pandas as pd
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from models.demand_forecast import DemandForecaster
from models.pricing_model import DynamicPricingModel

def test_demand_forecasting():
    """Test the demand forecasting model"""
    print("Testing Demand Forecasting Model...")
    
    # Create sample data
    data = {
        'date': pd.date_range('2024-01-01', periods=30, freq='D'),
        'product_id': ['PROD001'] * 30,
        'sales_quantity': [10, 12, 15, 8, 20, 18, 14, 16, 13, 19, 11, 17, 9, 22, 21, 
                          12, 15, 18, 14, 16, 19, 11, 17, 13, 20, 18, 15, 12, 16, 14],
        'price': [29.99] * 30
    }
    
    df = pd.DataFrame(data)
    
    # Test forecaster
    forecaster = DemandForecaster()
    results = forecaster.forecast_demand(df)
    
    print(f"✓ Forecast results generated successfully")
    print(f"  - Total products: {results.get('total_products', 0)}")
    print(f"  - Forecast days: {results.get('forecast_days', 0)}")
    print(f"  - Regression forecasts: {len(results.get('regression_forecast', {}))}")
    print(f"  - Moving average forecasts: {len(results.get('moving_average_forecast', {}))}")
    print(f"  - Trend analysis: {len(results.get('trend_analysis', {}))}")
    
    return True

def test_dynamic_pricing():
    """Test the dynamic pricing model"""
    print("\nTesting Dynamic Pricing Model...")
    
    # Create sample data with price variations
    data = {
        'date': pd.date_range('2024-01-01', periods=30, freq='D'),
        'product_id': ['PROD001'] * 30,
        'sales_quantity': [10, 12, 15, 8, 20, 18, 14, 16, 13, 19, 11, 17, 9, 22, 21, 
                          12, 15, 18, 14, 16, 19, 11, 17, 13, 20, 18, 15, 12, 16, 14],
        'price': [29.99, 30.99, 28.99, 31.99, 29.99, 30.99, 28.99, 31.99, 29.99, 30.99,
                  28.99, 31.99, 29.99, 30.99, 28.99, 31.99, 29.99, 30.99, 28.99, 31.99,
                  29.99, 30.99, 28.99, 31.99, 29.99, 30.99, 28.99, 31.99, 29.99, 30.99]
    }
    
    df = pd.DataFrame(data)
    
    # Test pricing model
    pricing_model = DynamicPricingModel()
    results = pricing_model.generate_pricing_recommendations(df)
    
    print(f"✓ Pricing recommendations generated successfully")
    print(f"  - Total products: {results.get('summary', {}).get('total_products', 0)}")
    print(f"  - Products with recommendations: {results.get('summary', {}).get('products_with_recommendations', 0)}")
    print(f"  - Elasticity data: {len(results.get('summary', {}).get('elasticity_data', {}))}")
    
    return True

def test_csv_loading():
    """Test loading the sample CSV file"""
    print("\nTesting CSV Loading...")
    
    try:
        df = pd.read_csv('sample_data.csv')
        print(f"✓ Sample CSV loaded successfully")
        print(f"  - Rows: {len(df)}")
        print(f"  - Columns: {list(df.columns)}")
        print(f"  - Products: {df['product_id'].nunique()}")
        print(f"  - Date range: {df['date'].min()} to {df['date'].max()}")
        return True
    except Exception as e:
        print(f"✗ Error loading CSV: {e}")
        return False

def main():
    """Run all tests"""
    print("=" * 50)
    print("AI Demand Forecasting & Dynamic Pricing - Model Tests")
    print("=" * 50)
    
    tests = [
        test_csv_loading,
        test_demand_forecasting,
        test_dynamic_pricing
    ]
    
    passed = 0
    total = len(tests)
    
    for test in tests:
        try:
            if test():
                passed += 1
        except Exception as e:
            print(f"✗ Test failed: {e}")
    
    print("\n" + "=" * 50)
    print(f"Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("🎉 All tests passed! The application is ready to run.")
        print("\nTo start the application:")
        print("1. Install dependencies: pip install -r requirements.txt")
        print("2. Run the app: python app.py")
        print("3. Open browser: http://localhost:5000")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    print("=" * 50)

if __name__ == "__main__":
    main()
