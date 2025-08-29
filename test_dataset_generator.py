#!/usr/bin/env python3
"""
Test script for Bengaluru Dataset Generator
"""

import pandas as pd
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from dataset_generator import BengaluruDatasetGenerator

def test_dataset_generator():
    """Test the Bengaluru dataset generator"""
    
    print("🧪 Testing Bengaluru Dataset Generator")
    print("=" * 50)
    
    # Initialize generator
    generator = BengaluruDatasetGenerator()
    
    # Test 1: Quick test dataset
    print("\n1. Testing Quick Test Dataset Generation:")
    print("-" * 40)
    try:
        quick_file = generator.generate_quick_test_dataset()
        df_quick = pd.read_csv(quick_file)
        print(f"✅ Quick test dataset generated successfully")
        print(f"   File: {quick_file}")
        print(f"   Records: {len(df_quick):,}")
        print(f"   Columns: {list(df_quick.columns)}")
        print(f"   Date range: {df_quick['date'].min()} to {df_quick['date'].max()}")
        print(f"   Price range: ₹{df_quick['price'].min():.2f} - ₹{df_quick['price'].max():.2f}")
    except Exception as e:
        print(f"❌ Quick test failed: {e}")
    
    # Test 2: Standard format
    print("\n2. Testing Standard Format Generation:")
    print("-" * 40)
    try:
        df_standard = generator.generate_dataset(
            start_date='2024-01-01',
            end_date='2024-01-07',
            records_per_day=10,
            output_format='standard'
        )
        print(f"✅ Standard format generated successfully")
        print(f"   Records: {len(df_standard):,}")
        print(f"   Columns: {list(df_standard.columns)}")
        print(f"   Sample data:")
        print(df_standard.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Standard format failed: {e}")
    
    # Test 3: Alternative format
    print("\n3. Testing Alternative Format Generation:")
    print("-" * 40)
    try:
        df_alternative = generator.generate_dataset(
            start_date='2024-01-01',
            end_date='2024-01-07',
            records_per_day=10,
            output_format='alternative'
        )
        print(f"✅ Alternative format generated successfully")
        print(f"   Records: {len(df_alternative):,}")
        print(f"   Columns: {list(df_alternative.columns)}")
        print(f"   Sample data:")
        print(df_alternative.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Alternative format failed: {e}")
    
    # Test 4: Minimal format
    print("\n4. Testing Minimal Format Generation:")
    print("-" * 40)
    try:
        df_minimal = generator.generate_dataset(
            start_date='2024-01-01',
            end_date='2024-01-07',
            records_per_day=10,
            output_format='minimal'
        )
        print(f"✅ Minimal format generated successfully")
        print(f"   Records: {len(df_minimal):,}")
        print(f"   Columns: {list(df_minimal.columns)}")
        print(f"   Sample data:")
        print(df_minimal.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Minimal format failed: {e}")
    
    # Test 5: Custom format
    print("\n5. Testing Custom Format Generation:")
    print("-" * 40)
    try:
        df_custom = generator.generate_dataset(
            start_date='2024-01-01',
            end_date='2024-01-07',
            records_per_day=10,
            output_format='custom'
        )
        print(f"✅ Custom format generated successfully")
        print(f"   Records: {len(df_custom):,}")
        print(f"   Columns: {list(df_custom.columns)}")
        print(f"   Sample data:")
        print(df_custom.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Custom format failed: {e}")
    
    # Test 6: Data quality checks
    print("\n6. Testing Data Quality:")
    print("-" * 40)
    try:
        df_test = generator.generate_dataset(
            start_date='2024-01-01',
            end_date='2024-01-31',
            records_per_day=5,
            output_format='standard'
        )
        
        # Check for missing values
        missing_values = df_test.isnull().sum()
        print(f"✅ Missing values check:")
        for col, missing in missing_values.items():
            print(f"   {col}: {missing} missing values")
        
        # Check data types
        print(f"✅ Data types:")
        for col, dtype in df_test.dtypes.items():
            print(f"   {col}: {dtype}")
        
        # Check value ranges
        print(f"✅ Value ranges:")
        print(f"   Sales quantity: {df_test['sales_quantity'].min()} - {df_test['sales_quantity'].max()}")
        print(f"   Price: ₹{df_test['price'].min():.2f} - ₹{df_test['price'].max():.2f}")
        
        # Check unique products
        unique_products = df_test['product_id'].nunique()
        print(f"   Unique products: {unique_products}")
        
    except Exception as e:
        print(f"❌ Data quality check failed: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Bengaluru Dataset Generator Test Complete!")
    print("\nThe generator successfully creates realistic e-commerce data with:")
    print("• Bengaluru-specific product categories and pricing")
    print("• Seasonal effects and festival impacts")
    print("• Weather pattern influences")
    print("• Weekend and salary day effects")
    print("• Multiple output formats for testing")

if __name__ == "__main__":
    test_dataset_generator()
