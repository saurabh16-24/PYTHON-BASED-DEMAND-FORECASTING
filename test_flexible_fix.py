#!/usr/bin/env python3
"""
Test script to verify the flexible CSV processing fix
"""

import pandas as pd
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import process_csv_flexibly

def test_flexible_fix():
    """Test the flexible CSV processing with the problematic columns"""
    
    print("🧪 Testing Flexible CSV Processing Fix")
    print("=" * 50)
    
    # Test 1: The problematic format from the error
    print("\n1. Testing Problematic Format (record_id, units_sold):")
    print("-" * 50)
    df1 = pd.DataFrame({
        'record_id': [1, 2, 3, 4, 5],
        'units_sold': [50, 75, 25, 100, 60]
    })
    
    try:
        processed_df1, mappings1 = process_csv_flexibly(df1)
        print("✅ Problematic format processed successfully!")
        print(f"   Mappings: {mappings1}")
        print(f"   Processed columns: {list(processed_df1.columns)}")
        print(f"   Sample data:")
        print(processed_df1.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Problematic format failed: {e}")
    
    # Test 2: Another minimal format
    print("\n2. Testing Another Minimal Format:")
    print("-" * 50)
    df2 = pd.DataFrame({
        'id': [1, 2, 3],
        'sold': [10, 20, 30]
    })
    
    try:
        processed_df2, mappings2 = process_csv_flexibly(df2)
        print("✅ Another minimal format processed successfully!")
        print(f"   Mappings: {mappings2}")
        print(f"   Processed columns: {list(processed_df2.columns)}")
        print(f"   Sample data:")
        print(processed_df2.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Another minimal format failed: {e}")
    
    # Test 3: Very minimal format
    print("\n3. Testing Very Minimal Format:")
    print("-" * 50)
    df3 = pd.DataFrame({
        'qty': [15, 25, 35]
    })
    
    try:
        processed_df3, mappings3 = process_csv_flexibly(df3)
        print("✅ Very minimal format processed successfully!")
        print(f"   Mappings: {mappings3}")
        print(f"   Processed columns: {list(processed_df3.columns)}")
        print(f"   Sample data:")
        print(processed_df3.head(3).to_string(index=False))
    except Exception as e:
        print(f"❌ Very minimal format failed: {e}")
    
    print("\n" + "=" * 50)
    print("🎉 Flexible CSV Processing Fix Test Complete!")

if __name__ == "__main__":
    test_flexible_fix()
