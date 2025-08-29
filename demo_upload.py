#!/usr/bin/env python3
"""
Demo script to show how to upload Bengaluru datasets to test the flexible CSV upload
"""

import os
import glob
import pandas as pd

def list_generated_datasets():
    """List all generated Bengaluru datasets"""
    
    print("🏙️  Bengaluru E-Commerce Datasets Available")
    print("=" * 60)
    
    sample_data_dir = "sample_data"
    if not os.path.exists(sample_data_dir):
        print("❌ No sample_data directory found. Run dataset_generator.py first.")
        return []
    
    # Find all CSV files
    csv_files = glob.glob(os.path.join(sample_data_dir, "*.csv"))
    
    if not csv_files:
        print("❌ No CSV files found in sample_data directory.")
        return []
    
    datasets = []
    
    for i, filepath in enumerate(csv_files, 1):
        filename = os.path.basename(filepath)
        file_size = os.path.getsize(filepath) / 1024  # KB
        
        # Read first few lines to determine format
        try:
            df = pd.read_csv(filepath, nrows=3)
            columns = list(df.columns)
            
            # Determine format type
            if 'date' in columns and 'product_id' in columns:
                format_type = "Standard"
            elif 'timestamp' in columns and 'sku' in columns:
                format_type = "Alternative"
            elif 'period' in columns and 'demand' in columns:
                format_type = "Minimal"
            elif 'day' in columns and 'location' in columns:
                format_type = "Custom"
            else:
                format_type = "Unknown"
            
            # Count total records
            total_records = len(pd.read_csv(filepath))
            
            datasets.append({
                'number': i,
                'filename': filename,
                'filepath': filepath,
                'format': format_type,
                'columns': columns,
                'records': total_records,
                'size_kb': file_size
            })
            
        except Exception as e:
            print(f"❌ Error reading {filename}: {e}")
    
    # Display datasets
    for dataset in datasets:
        print(f"\n{dataset['number']}. {dataset['filename']}")
        print(f"   📊 Format: {dataset['format']}")
        print(f"   📈 Records: {dataset['records']:,}")
        print(f"   💾 Size: {dataset['size_kb']:.1f} KB")
        print(f"   📋 Columns: {', '.join(dataset['columns'])}")
    
    return datasets

def show_upload_instructions():
    """Show instructions for uploading datasets"""
    
    print("\n" + "=" * 60)
    print("🚀 How to Upload and Test These Datasets")
    print("=" * 60)
    
    print("\n1️⃣  Start the Web Application:")
    print("   python app.py")
    
    print("\n2️⃣  Open Your Browser:")
    print("   Navigate to: http://127.0.0.1:5000")
    
    print("\n3️⃣  Upload Datasets:")
    print("   • Go to 'Upload Data' page")
    print("   • Drag and drop any CSV file from the sample_data folder")
    print("   • Watch the system automatically detect and map columns")
    print("   • View the column mapping feedback")
    
    print("\n4️⃣  Test Different Formats:")
    print("   • Standard Format: date, product_id, sales_quantity, price")
    print("   • Alternative Format: timestamp, sku, qty, unit_price")
    print("   • Minimal Format: period, demand (auto-generates missing columns)")
    print("   • Custom Format: day, item, units, cost, location, category")
    
    print("\n5️⃣  Explore Results:")
    print("   • View demand forecasting with realistic Bengaluru patterns")
    print("   • Analyze dynamic pricing recommendations")
    print("   • Check seasonal effects and festival impacts")

def show_sample_data_preview():
    """Show a preview of the generated data"""
    
    print("\n" + "=" * 60)
    print("📋 Sample Data Preview")
    print("=" * 60)
    
    sample_data_dir = "sample_data"
    quick_test_file = os.path.join(sample_data_dir, "bengaluru_quick_test.csv")
    
    if os.path.exists(quick_test_file):
        try:
            df = pd.read_csv(quick_test_file, nrows=5)
            print("\nQuick Test Dataset Sample:")
            print(df.to_string(index=False))
            
            # Show some statistics
            print(f"\n📊 Dataset Statistics:")
            print(f"   Total Records: {len(pd.read_csv(quick_test_file)):,}")
            print(f"   Date Range: {df['date'].min()} to {df['date'].max()}")
            print(f"   Price Range: ₹{df['price'].min():.2f} - ₹{df['price'].max():.2f}")
            print(f"   Sales Range: {df['sales_quantity'].min()} - {df['sales_quantity'].max()} units")
            
            # Show unique products
            unique_products = df['product_id'].nunique()
            print(f"   Unique Products: {unique_products}")
            
        except Exception as e:
            print(f"❌ Error reading sample data: {e}")
    else:
        print("❌ Quick test dataset not found. Run dataset_generator.py first.")

def main():
    """Main function to demonstrate the datasets"""
    
    print("🏙️  Bengaluru E-Commerce Dataset Demo")
    print("=" * 60)
    print("This demo shows the generated datasets for testing the flexible CSV upload.")
    print()
    
    # List available datasets
    datasets = list_generated_datasets()
    
    if not datasets:
        print("\n❌ No datasets found. Please run dataset_generator.py first:")
        print("   python dataset_generator.py")
        return
    
    # Show sample data preview
    show_sample_data_preview()
    
    # Show upload instructions
    show_upload_instructions()
    
    print("\n" + "=" * 60)
    print("🎯 Testing Recommendations")
    print("=" * 60)
    
    print("\n📝 Test Sequence:")
    print("1. Start with 'bengaluru_quick_test.csv' (620 records)")
    print("2. Try 'bengaluru_ecommerce_standard_*.csv' (2,730 records)")
    print("3. Test 'bengaluru_ecommerce_alternative_*.csv' (different column names)")
    print("4. Experiment with 'bengaluru_ecommerce_minimal_*.csv' (auto-generated columns)")
    print("5. Explore 'bengaluru_ecommerce_custom_*.csv' (extended data with locations)")
    
    print("\n🔍 What to Look For:")
    print("• Column mapping accuracy")
    print("• Date format detection")
    print("• Auto-generation of missing columns")
    print("• Realistic demand forecasting patterns")
    print("• Dynamic pricing recommendations")
    print("• Bengaluru-specific seasonal effects")
    
    print("\n🎉 Ready to test your flexible CSV upload system!")

if __name__ == "__main__":
    main()
