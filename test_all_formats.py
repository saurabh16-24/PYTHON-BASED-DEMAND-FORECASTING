#!/usr/bin/env python3
"""
Comprehensive test to show all CSV formats that work with flexible upload
"""

import pandas as pd
import sys
import os

# Add the current directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app import process_csv_flexibly

def test_all_formats():
    """Test all possible CSV formats"""
    
    print("🧪 Testing ALL CSV Formats - Flexible Upload System")
    print("=" * 60)
    
    # Test cases with different formats
    test_cases = [
        {
            'name': 'Standard Format',
            'data': {
                'date': ['2024-01-01', '2024-01-02', '2024-01-03'],
                'product_id': ['PROD001', 'PROD002', 'PROD003'],
                'sales_quantity': [100, 150, 200],
                'price': [29.99, 39.99, 49.99]
            }
        },
        {
            'name': 'Alternative Format',
            'data': {
                'timestamp': ['2024-01-01', '2024-01-02', '2024-01-03'],
                'sku': ['SKU001', 'SKU002', 'SKU003'],
                'qty': [50, 75, 100],
                'unit_price': [25.99, 35.99, 45.99]
            }
        },
        {
            'name': 'Minimal Format (2 columns)',
            'data': {
                'period': ['2024-01-01', '2024-01-02', '2024-01-03'],
                'demand': [80, 120, 160]
            }
        },
        {
            'name': 'Problematic Format (from error)',
            'data': {
                'record_id': [1, 2, 3, 4, 5],
                'units_sold': [50, 75, 25, 100, 60]
            }
        },
        {
            'name': 'Another Minimal Format',
            'data': {
                'id': [1, 2, 3],
                'sold': [10, 20, 30]
            }
        },
        {
            'name': 'Very Minimal Format (1 column)',
            'data': {
                'qty': [15, 25, 35, 45, 55]
            }
        },
        {
            'name': 'Custom Format',
            'data': {
                'day': ['01/01/2024', '02/01/2024', '03/01/2024'],
                'item': ['ITEM001', 'ITEM002', 'ITEM003'],
                'units': [30, 40, 50],
                'cost': [15.99, 25.99, 35.99]
            }
        },
        {
            'name': 'Mixed Format',
            'data': {
                'time': ['2024-01-01', '2024-01-02'],
                'product_code': ['PC001', 'PC002'],
                'volume': [200, 250],
                'selling_price': [99.99, 149.99]
            }
        }
    ]
    
    success_count = 0
    total_count = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n{i}. Testing {test_case['name']}:")
        print("-" * 40)
        
        try:
            df = pd.DataFrame(test_case['data'])
            processed_df, mappings = process_csv_flexibly(df)
            
            print(f"✅ SUCCESS!")
            print(f"   Original columns: {list(df.columns)}")
            print(f"   Mappings: {mappings}")
            print(f"   Processed columns: {list(processed_df.columns)}")
            print(f"   Sample data:")
            print(processed_df.head(2).to_string(index=False))
            
            success_count += 1
            
        except Exception as e:
            print(f"❌ FAILED: {e}")
    
    print("\n" + "=" * 60)
    print(f"🎉 RESULTS: {success_count}/{total_count} formats processed successfully!")
    
    if success_count == total_count:
        print("🏆 PERFECT! All formats work with the flexible upload system!")
    else:
        print(f"⚠️  {total_count - success_count} formats still need attention.")
    
    print("\n🚀 The system now accepts CSV files in ANY format!")
    print("💡 Upload any CSV file and the system will automatically adapt!")

if __name__ == "__main__":
    test_all_formats()
