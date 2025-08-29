#!/usr/bin/env python3
"""
Debug script to test the pricing model and identify why no data is being shown
"""

import pandas as pd
import json
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import process_csv_flexibly
from models.pricing_model import DynamicPricingModel

def test_pricing_model():
    """Test the pricing model with sample data"""
    
    print("🔍 Debugging Pricing Model")
    print("=" * 50)
    
    # Create test data with potential pricing issues
    test_data = {
        'record_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        'units_sold': [50, 75, 25, 100, 60, 80, 90, 70, 85, 95]
    }
    
    df = pd.DataFrame(test_data)
    
    print("1. Processing CSV data...")
    try:
        processed_df, mappings = process_csv_flexibly(df)
        print(f"✅ CSV processing successful!")
        print(f"   Processed data shape: {processed_df.shape}")
        print(f"   Columns: {list(processed_df.columns)}")
        print(f"   Sample data:")
        print(processed_df.head())
    except Exception as e:
        print(f"❌ CSV processing failed: {e}")
        return False
    
    print("\n2. Testing pricing model...")
    try:
        pricing_model = DynamicPricingModel()
        
        # Test each method individually
        print("\n   Testing calculate_price_elasticity...")
        elasticity_data = pricing_model.calculate_price_elasticity(processed_df)
        print(f"   Elasticity data: {len(elasticity_data)} products")
        if elasticity_data:
            print(f"   Sample elasticity: {list(elasticity_data.items())[:2]}")
        
        print("\n   Testing rule_based_pricing...")
        rule_prices = pricing_model.rule_based_pricing(processed_df)
        print(f"   Rule-based prices: {len(rule_prices)} products")
        if rule_prices:
            print(f"   Sample rule prices: {list(rule_prices.items())[:2]}")
        
        print("\n   Testing elasticity_based_pricing...")
        elasticity_prices = pricing_model.elasticity_based_pricing(processed_df, elasticity_data)
        print(f"   Elasticity prices: {len(elasticity_prices)} products")
        if elasticity_prices:
            print(f"   Sample elasticity prices: {list(elasticity_prices.items())[:2]}")
        
        print("\n   Testing seasonal_pricing...")
        seasonal_data = pricing_model.seasonal_pricing(processed_df)
        print(f"   Seasonal data: {len(seasonal_data)} products")
        if seasonal_data:
            print(f"   Sample seasonal data: {list(seasonal_data.items())[:2]}")
        
        print("\n   Testing generate_pricing_recommendations...")
        results = pricing_model.generate_pricing_recommendations(processed_df)
        print(f"   Final results: {len(results.get('pricing_recommendations', {}))} products")
        
        # Check summary
        summary = results.get('summary', {})
        print(f"   Summary: {summary}")
        
        # Check if we have final recommendations
        recommendations = results.get('pricing_recommendations', {})
        final_recs = [r for r in recommendations.values() if 'final_recommendation' in r]
        print(f"   Products with final recommendations: {len(final_recs)}")
        
        if final_recs:
            print(f"   Sample final recommendation: {final_recs[0]}")
        
        return True
        
    except Exception as e:
        print(f"❌ Pricing model failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_with_real_data():
    """Test with real uploaded data"""
    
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
                    print(f"   Data shape: {df.shape}")
                    
                    processed_df, mappings = process_csv_flexibly(df)
                    pricing_model = DynamicPricingModel()
                    results = pricing_model.generate_pricing_recommendations(processed_df)
                    
                    # Check results
                    recommendations = results.get('pricing_recommendations', {})
                    final_recs = [r for r in recommendations.values() if 'final_recommendation' in r]
                    print(f"   Products with final recommendations: {len(final_recs)}")
                    
                    summary = results.get('summary', {})
                    print(f"   Summary: {summary}")
                    
                    # Test JSON serialization
                    json_string = json.dumps(results, indent=2)
                    print(f"   ✅ JSON serialization successful!")
                    print(f"   JSON length: {len(json_string)} characters")
                    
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
    success1 = test_pricing_model()
    
    # Test with real data
    success2 = test_with_real_data()
    
    print("\n" + "=" * 50)
    if success1 and success2:
        print("🎉 Pricing Model Debug Complete!")
        print("✅ Check the output above for issues")
    else:
        print("❌ Some tests failed. Please check the errors above.")
    
    print("=" * 50)
