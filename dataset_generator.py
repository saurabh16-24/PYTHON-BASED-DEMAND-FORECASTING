#!/usr/bin/env python3
"""
Bengaluru E-Commerce Dataset Generator
Creates realistic sales data for testing the AI Demand Forecasting and Dynamic Pricing system
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import random
import json
import os

class BengaluruDatasetGenerator:
    def __init__(self):
        """Initialize the dataset generator with Bengaluru-specific data"""
        
        # Bengaluru-specific product categories and items
        self.product_categories = {
            'Electronics': {
                'products': [
                    {'name': 'Smartphone', 'base_price': 25000, 'price_range': (20000, 35000)},
                    {'name': 'Laptop', 'base_price': 45000, 'price_range': (35000, 80000)},
                    {'name': 'Headphones', 'base_price': 1500, 'price_range': (800, 3000)},
                    {'name': 'Power Bank', 'base_price': 1200, 'price_range': (800, 2000)},
                    {'name': 'Bluetooth Speaker', 'base_price': 800, 'price_range': (500, 1500)}
                ],
                'demand_factor': 1.2,  # High demand in tech city
                'seasonality': {'peak_months': [11, 12, 1], 'low_months': [6, 7, 8]}
            },
            'Fashion': {
                'products': [
                    {'name': 'T-Shirt', 'base_price': 800, 'price_range': (500, 1500)},
                    {'name': 'Jeans', 'base_price': 1500, 'price_range': (1000, 2500)},
                    {'name': 'Sneakers', 'base_price': 2000, 'price_range': (1500, 4000)},
                    {'name': 'Dress', 'base_price': 1200, 'price_range': (800, 2000)},
                    {'name': 'Handbag', 'base_price': 1800, 'price_range': (1200, 3000)}
                ],
                'demand_factor': 1.0,
                'seasonality': {'peak_months': [10, 11, 12], 'low_months': [4, 5, 6]}
            },
            'Home & Kitchen': {
                'products': [
                    {'name': 'Coffee Maker', 'base_price': 2500, 'price_range': (1800, 4000)},
                    {'name': 'Blender', 'base_price': 1200, 'price_range': (800, 2000)},
                    {'name': 'Bed Sheet Set', 'base_price': 800, 'price_range': (500, 1500)},
                    {'name': 'Storage Box', 'base_price': 400, 'price_range': (250, 800)},
                    {'name': 'Wall Clock', 'base_price': 600, 'price_range': (400, 1000)}
                ],
                'demand_factor': 0.9,
                'seasonality': {'peak_months': [8, 9, 10], 'low_months': [1, 2, 3]}
            },
            'Books': {
                'products': [
                    {'name': 'Programming Book', 'base_price': 500, 'price_range': (300, 800)},
                    {'name': 'Novel', 'base_price': 300, 'price_range': (200, 500)},
                    {'name': 'Cookbook', 'base_price': 400, 'price_range': (250, 600)},
                    {'name': 'Self-Help Book', 'base_price': 350, 'price_range': (250, 500)},
                    {'name': 'Children Book', 'base_price': 200, 'price_range': (150, 350)}
                ],
                'demand_factor': 0.8,
                'seasonality': {'peak_months': [6, 7, 8], 'low_months': [11, 12, 1]}
            }
        }
        
        # Bengaluru-specific locations and demographics
        self.locations = [
            'Koramangala', 'Indiranagar', 'Whitefield', 'Electronic City', 'Marathahalli',
            'HSR Layout', 'JP Nagar', 'Bannerghatta Road', 'Sarjapur Road', 'Bellandur',
            'Hebbal', 'Yelahanka', 'Malleswaram', 'Rajajinagar', 'Vijayanagar'
        ]
        
        # Bengaluru weather patterns (affects demand)
        self.weather_patterns = {
            'summer': {'months': [3, 4, 5], 'demand_multiplier': 0.8},
            'monsoon': {'months': [6, 7, 8, 9], 'demand_multiplier': 0.9},
            'winter': {'months': [11, 12, 1, 2], 'demand_multiplier': 1.1}
        }
        
        # Bengaluru-specific events and festivals
        self.events = {
            '2024-01-26': {'name': 'Republic Day', 'demand_multiplier': 1.3},
            '2024-08-15': {'name': 'Independence Day', 'demand_multiplier': 1.2},
            '2024-10-02': {'name': 'Gandhi Jayanti', 'demand_multiplier': 1.1},
            '2024-11-14': {'name': 'Diwali', 'demand_multiplier': 1.8},
            '2024-12-25': {'name': 'Christmas', 'demand_multiplier': 1.4},
            '2024-01-15': {'name': 'Pongal', 'demand_multiplier': 1.2},
            '2024-03-25': {'name': 'Holi', 'demand_multiplier': 1.3}
        }
    
    def generate_product_id(self, category, product_name):
        """Generate a realistic product ID"""
        category_code = category[:3].upper()
        product_code = product_name.replace(' ', '')[:5].upper()
        return f"{category_code}-{product_code}-{random.randint(1000, 9999)}"
    
    def calculate_demand(self, base_demand, date, category, product_info):
        """Calculate realistic demand based on various factors"""
        month = date.month
        day_of_week = date.weekday()
        
        # Base demand
        demand = base_demand
        
        # Weekend effect (higher sales on weekends)
        if day_of_week >= 5:  # Saturday and Sunday
            demand *= 1.3
        
        # Monthly salary effect (higher sales after salary day - typically 1st week)
        if date.day <= 7:
            demand *= 1.2
        
        # Seasonal effect
        category_data = self.product_categories[category]
        if month in category_data['seasonality']['peak_months']:
            demand *= 1.4
        elif month in category_data['seasonality']['low_months']:
            demand *= 0.7
        
        # Weather effect
        for season, pattern in self.weather_patterns.items():
            if month in pattern['months']:
                demand *= pattern['demand_multiplier']
                break
        
        # Event effect
        date_str = date.strftime('%Y-%m-%d')
        if date_str in self.events:
            demand *= self.events[date_str]['demand_multiplier']
        
        # Category demand factor
        demand *= category_data['demand_factor']
        
        # Add some randomness
        demand *= random.uniform(0.8, 1.2)
        
        return max(1, int(demand))
    
    def calculate_price(self, base_price, date, demand):
        """Calculate dynamic pricing based on demand and date"""
        # Base price variation
        price = base_price * random.uniform(0.9, 1.1)
        
        # Demand-based pricing
        if demand > 50:
            price *= 1.1  # Increase price for high demand
        elif demand < 10:
            price *= 0.9  # Decrease price for low demand
        
        # Weekend pricing
        if date.weekday() >= 5:
            price *= 1.05
        
        # Event pricing
        date_str = date.strftime('%Y-%m-%d')
        if date_str in self.events:
            price *= 1.15  # Premium pricing during events
        
        return round(price, 2)
    
    def generate_dataset(self, start_date='2024-01-01', end_date='2024-12-31', 
                        records_per_day=50, output_format='standard'):
        """
        Generate a comprehensive dataset
        
        Args:
            start_date: Start date for the dataset
            end_date: End date for the dataset
            records_per_day: Number of records to generate per day
            output_format: 'standard', 'alternative', 'minimal', or 'custom'
        """
        
        print(f"🚀 Generating Bengaluru E-Commerce Dataset")
        print(f"📅 Date Range: {start_date} to {end_date}")
        print(f"📊 Records per day: {records_per_day}")
        print(f"🎯 Output format: {output_format}")
        print("=" * 60)
        
        start = datetime.strptime(start_date, '%Y-%m-%d')
        end = datetime.strptime(end_date, '%Y-%m-%d')
        
        data = []
        total_days = (end - start).days + 1
        
        for day_num in range(total_days):
            current_date = start + timedelta(days=day_num)
            
            # Generate records for this day
            daily_records = records_per_day
            
            for _ in range(daily_records):
                # Select random category and product
                category = random.choice(list(self.product_categories.keys()))
                product_info = random.choice(self.product_categories[category]['products'])
                
                # Generate product ID
                product_id = self.generate_product_id(category, product_info['name'])
                
                # Calculate demand
                base_demand = random.randint(5, 30)
                demand = self.calculate_demand(base_demand, current_date, category, product_info)
                
                # Calculate price
                price = self.calculate_price(product_info['base_price'], current_date, demand)
                
                # Add location
                location = random.choice(self.locations)
                
                # Create record based on output format
                if output_format == 'standard':
                    record = {
                        'date': current_date.strftime('%Y-%m-%d'),
                        'product_id': product_id,
                        'sales_quantity': demand,
                        'price': price
                    }
                elif output_format == 'alternative':
                    record = {
                        'timestamp': current_date.strftime('%Y-%m-%d'),
                        'sku': product_id,
                        'qty': demand,
                        'unit_price': price
                    }
                elif output_format == 'minimal':
                    record = {
                        'period': current_date.strftime('%Y-%m-%d'),
                        'demand': demand
                    }
                elif output_format == 'custom':
                    record = {
                        'day': current_date.strftime('%d/%m/%Y'),
                        'item': product_id,
                        'units': demand,
                        'cost': price,
                        'location': location,
                        'category': category
                    }
                else:
                    record = {
                        'date': current_date.strftime('%Y-%m-%d'),
                        'product_id': product_id,
                        'sales_quantity': demand,
                        'price': price
                    }
                
                data.append(record)
            
            # Progress indicator
            if day_num % 30 == 0:
                progress = (day_num / total_days) * 100
                print(f"📈 Progress: {progress:.1f}% ({day_num}/{total_days} days)")
        
        df = pd.DataFrame(data)
        
        print(f"✅ Dataset generated successfully!")
        print(f"📊 Total records: {len(df):,}")
        
        # Calculate date range based on available columns
        date_col = None
        if 'date' in df.columns:
            date_col = 'date'
        elif 'timestamp' in df.columns:
            date_col = 'timestamp'
        elif 'period' in df.columns:
            date_col = 'period'
        elif 'day' in df.columns:
            date_col = 'day'
        
        if date_col:
            print(f"📅 Date range: {df.iloc[0][date_col]} to {df.iloc[-1][date_col]}")
        else:
            print(f"📅 Date information not available in this format")
        
        # Calculate price range based on available columns
        price_col = None
        if 'price' in df.columns:
            price_col = 'price'
        elif 'unit_price' in df.columns:
            price_col = 'unit_price'
        elif 'cost' in df.columns:
            price_col = 'cost'
        
        if price_col:
            print(f"💰 Price range: ₹{df[price_col].min():.2f} - ₹{df[price_col].max():.2f}")
        else:
            print(f"💰 Price information not available in this format")
        
        return df
    
    def save_dataset(self, df, filename=None, output_format='standard'):
        """Save the dataset to CSV file"""
        if filename is None:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"bengaluru_ecommerce_{output_format}_{timestamp}.csv"
        
        filepath = os.path.join('sample_data', filename)
        os.makedirs('sample_data', exist_ok=True)
        
        df.to_csv(filepath, index=False)
        print(f"💾 Dataset saved to: {filepath}")
        
        return filepath
    
    def generate_multiple_formats(self, start_date='2024-01-01', end_date='2024-12-31', 
                                 records_per_day=30):
        """Generate datasets in multiple formats for testing"""
        
        formats = ['standard', 'alternative', 'minimal', 'custom']
        generated_files = []
        
        print("🔄 Generating datasets in multiple formats...")
        print("=" * 60)
        
        for format_type in formats:
            print(f"\n📝 Generating {format_type.upper()} format...")
            df = self.generate_dataset(start_date, end_date, records_per_day, format_type)
            filepath = self.save_dataset(df, output_format=format_type)
            generated_files.append(filepath)
            
            # Show sample data
            print(f"📋 Sample data ({format_type}):")
            print(df.head(3).to_string(index=False))
            print("-" * 40)
        
        return generated_files
    
    def generate_quick_test_dataset(self):
        """Generate a small dataset for quick testing"""
        print("⚡ Generating quick test dataset...")
        
        df = self.generate_dataset(
            start_date='2024-01-01',
            end_date='2024-01-31',
            records_per_day=20,
            output_format='standard'
        )
        
        filepath = self.save_dataset(df, 'bengaluru_quick_test.csv')
        
        print(f"✅ Quick test dataset ready: {filepath}")
        print(f"📊 Records: {len(df):,}")
        
        return filepath

def main():
    """Main function to demonstrate the dataset generator"""
    
    print("🏙️  Bengaluru E-Commerce Dataset Generator")
    print("=" * 60)
    print("This generator creates realistic sales data based on Bengaluru market patterns")
    print("including seasonal effects, festivals, weather patterns, and local demographics.")
    print()
    
    # Initialize generator
    generator = BengaluruDatasetGenerator()
    
    # Generate quick test dataset
    print("1️⃣  Generating Quick Test Dataset (1 month, 20 records/day)")
    quick_file = generator.generate_quick_test_dataset()
    
    print("\n" + "=" * 60)
    
    # Generate multiple format datasets
    print("2️⃣  Generating Multiple Format Datasets (3 months, 30 records/day)")
    files = generator.generate_multiple_formats(
        start_date='2024-01-01',
        end_date='2024-03-31',
        records_per_day=30
    )
    
    print("\n" + "=" * 60)
    print("🎉 Dataset Generation Complete!")
    print("\n📁 Generated Files:")
    for i, filepath in enumerate([quick_file] + files, 1):
        print(f"   {i}. {os.path.basename(filepath)}")
    
    print("\n🚀 Ready to test the flexible CSV upload functionality!")
    print("💡 Upload any of these files to see how the system handles different formats.")

if __name__ == "__main__":
    main()
