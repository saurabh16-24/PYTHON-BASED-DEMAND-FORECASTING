#!/usr/bin/env python3
"""
Test script for flexible CSV upload functionality
"""

import pandas as pd
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import process_csv_flexibly

def test_csv_processing():
    """Test the flexible CSV processing with different formats"""
    
    print("🧪 Testing Flexible CSV Processing")
    print("=" * 50)
    
    # Test 1: Standard format
    print("\n1. Testing Standard Format:")
    print("-" * 30)
    df1 = pd.DataFrame({
        'date': ['2024-01-01', '2024-01-02', '2024-01-03'],
        'product_id': ['PROD001', 'PROD001', 'PROD001'],
        'sales_quantity': [100, 120, 110],
        'price': [29.99, 29.99, 29.99]
    })
    
    try:
        processed_df1, mappings1 = process_csv_flexibly(df1)
        print("✅ Standard format processed successfully")
        print(f"   Mappings: {mappings1}")
        print(f"   Processed columns: {list(processed_df1.columns)}")
    except Exception as e:
        print(f"❌ Standard format failed: {e}")
    
    # Test 2: Alternative format
    print("\n2. Testing Alternative Format:")
    print("-" * 30)
    df2 = pd.DataFrame({
        'timestamp': ['2024-01-01', '2024-01-02', '2024-01-03'],
        'sku': ['SKU001', 'SKU001', 'SKU001'],
        'qty': [100, 120, 110],
        'unit_price': [29.99, 29.99, 29.99]
    })
    
    try:
        processed_df2, mappings2 = process_csv_flexibly(df2)
        print("✅ Alternative format processed successfully")
        print(f"   Mappings: {mappings2}")
        print(f"   Processed columns: {list(processed_df2.columns)}")
    except Exception as e:
        print(f"❌ Alternative format failed: {e}")
    
    # Test 3: Minimal format (missing some columns)
    print("\n3. Testing Minimal Format:")
    print("-" * 30)
    df3 = pd.DataFrame({
        'period': ['2024-01-01', '2024-01-02', '2024-01-03'],
        'demand': [100, 120, 110]
    })
    
    try:
        processed_df3, mappings3 = process_csv_flexibly(df3)
        print("✅ Minimal format processed successfully")
        print(f"   Mappings: {mappings3}")
        print(f"   Processed columns: {list(processed_df3.columns)}")
        print(f"   Generated product_ids: {processed_df3['product_id'].unique()}")
        print(f"   Generated prices: {processed_df3['price'].unique()}")
    except Exception as e:
        print(f"❌ Minimal format failed: {e}")
    
    # Test 4: Different date format
    print("\n4. Testing Different Date Format:")
    print("-" * 30)
    df4 = pd.DataFrame({
        'day': ['01/01/2024', '02/01/2024', '03/01/2024'],
        'item': ['ITEM001', 'ITEM001', 'ITEM001'],
        'units': [100, 120, 110],
        'cost': [29.99, 29.99, 29.99]
    })
    
    try:
        processed_df4, mappings4 = process_csv_flexibly(df4)
        print("✅ Different date format processed successfully")
        print(f"   Mappings: {mappings4}")
        print(f"   Processed columns: {list(processed_df4.columns)}")
        print(f"   Date range: {processed_df4['date'].min()} to {processed_df4['date'].max()}")
    except Exception as e:
        print(f"❌ Different date format failed: {e}")
    
    # Test 5: Completely different format
    print("\n5. Testing Completely Different Format:")
    print("-" * 30)
    df5 = pd.DataFrame({
        'time': ['2024-01-01', '2024-01-02', '2024-01-03'],
        'product_code': ['PC001', 'PC001', 'PC001'],
        'volume': [100, 120, 110],
        'selling_price': [29.99, 29.99, 29.99]
    })
    
    try:
        processed_df5, mappings5 = process_csv_flexibly(df5)
        print("✅ Completely different format processed successfully")
        print(f"   Mappings: {mappings5}")
        print(f"   Processed columns: {list(processed_df5.columns)}")
    except Exception as e:
        print(f"❌ Completely different format failed: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Flexible CSV Processing Test Complete!")
    print("\nThe system can now handle various CSV formats:")
    print("• Standard: date, product_id, sales_quantity, price")
    print("• Alternative: timestamp, sku, qty, unit_price")
    print("• Minimal: period, demand (with auto-generated missing columns)")
    print("• Custom: day, item, units, cost")
    print("• Any combination of supported column names!")

if __name__ == "__main__":
    test_csv_processing()
