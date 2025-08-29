# 🏙️ Bengaluru E-Commerce Dataset Generator Guide

## Overview

The Bengaluru Dataset Generator creates realistic e-commerce sales data specifically designed for testing the AI-Powered Demand Forecasting and Dynamic Pricing system. It generates data that reflects real-world patterns found in Bengaluru's e-commerce market.

## 🚀 Quick Start

### 1. Generate Quick Test Dataset
```bash
python dataset_generator.py
```

This will create:
- **Quick test dataset**: 1 month, 20 records/day (620 total records)
- **Multiple format datasets**: 3 months, 30 records/day in different formats

### 2. Test the Generator
```bash
python test_dataset_generator.py
```

## 📊 Generated Datasets

### Available Files

| File | Format | Records | Description |
|------|--------|---------|-------------|
| `bengaluru_quick_test.csv` | Standard | 620 | Quick test dataset (1 month) |
| `bengaluru_ecommerce_standard_*.csv` | Standard | 2,730 | Full dataset with standard columns |
| `bengaluru_ecommerce_alternative_*.csv` | Alternative | 2,730 | Dataset with alternative column names |
| `bengaluru_ecommerce_minimal_*.csv` | Minimal | 2,730 | Minimal dataset (missing columns auto-generated) |
| `bengaluru_ecommerce_custom_*.csv` | Custom | 2,730 | Extended dataset with location and category |

### Format Examples

#### 1. Standard Format
```csv
date,product_id,sales_quantity,price
2024-01-01,ELE-SMART-6807,48,27055.29
2024-01-01,FAS-T-SHI-3129,10,739.75
2024-01-01,BOO-NOVEL-5080,19,271.63
```

#### 2. Alternative Format
```csv
timestamp,sku,qty,unit_price
2024-01-01,FAS-JEANS-6741,11,1546.58
2024-01-01,HOM-BEDSH-2205,4,722.74
2024-01-01,BOO-COOKB-6715,10,426.88
```

#### 3. Minimal Format
```csv
period,demand
2024-01-01,31
2024-01-01,11
2024-01-01,12
```

#### 4. Custom Format
```csv
day,item,units,cost,location,category
01/01/2024,ELE-HEADP-5883,44,1361.19,Electronic City,Electronics
01/01/2024,HOM-WALLC-4835,5,538.92,Yelahanka,Home & Kitchen
01/01/2024,FAS-DRESS-1048,13,1250.56,Sarjapur Road,Fashion
```

## 🏙️ Bengaluru-Specific Features

### Product Categories
- **Electronics**: Smartphones, Laptops, Headphones, Power Banks, Bluetooth Speakers
- **Fashion**: T-Shirts, Jeans, Sneakers, Dresses, Handbags
- **Home & Kitchen**: Coffee Makers, Blenders, Bed Sheets, Storage Boxes, Wall Clocks
- **Books**: Programming Books, Novels, Cookbooks, Self-Help Books, Children Books

### Bengaluru Locations
- Koramangala, Indiranagar, Whitefield, Electronic City, Marathahalli
- HSR Layout, JP Nagar, Bannerghatta Road, Sarjapur Road, Bellandur
- Hebbal, Yelahanka, Malleswaram, Rajajinagar, Vijayanagar

### Realistic Patterns

#### 1. Seasonal Effects
- **Electronics**: Peak in Nov-Dec-Jan (festival season)
- **Fashion**: Peak in Oct-Nov-Dec (festival and wedding season)
- **Home & Kitchen**: Peak in Aug-Sep-Oct (post-monsoon)
- **Books**: Peak in Jun-Jul-Aug (academic year start)

#### 2. Weather Patterns
- **Summer** (Mar-Apr-May): Reduced demand (0.8x multiplier)
- **Monsoon** (Jun-Jul-Aug-Sep): Slightly reduced demand (0.9x multiplier)
- **Winter** (Nov-Dec-Jan-Feb): Increased demand (1.1x multiplier)

#### 3. Festival Effects
- **Diwali** (Nov 14): 1.8x demand multiplier
- **Christmas** (Dec 25): 1.4x demand multiplier
- **Republic Day** (Jan 26): 1.3x demand multiplier
- **Holi** (Mar 25): 1.3x demand multiplier
- **Independence Day** (Aug 15): 1.2x demand multiplier

#### 4. Weekly Patterns
- **Weekends**: 1.3x demand multiplier
- **Salary Week** (1st week of month): 1.2x demand multiplier

#### 5. Dynamic Pricing
- **High Demand** (>50 units): 1.1x price multiplier
- **Low Demand** (<10 units): 0.9x price multiplier
- **Weekend Pricing**: 1.05x price multiplier
- **Festival Pricing**: 1.15x price multiplier

## 🧪 Testing the Flexible Upload

### Step 1: Start the Web Application
```bash
python app.py
```

### Step 2: Open the Application
Navigate to: `http://127.0.0.1:5000`

### Step 3: Upload Different Formats
1. Go to **Upload Data** page
2. Upload any of the generated CSV files
3. Watch the system automatically detect and map columns
4. View the column mapping feedback
5. Explore forecasting and pricing results

### Expected Results

#### Standard Format Upload
- ✅ Columns mapped: `date → date`, `product_id → product_id`, `sales_quantity → sales_quantity`, `price → price`
- ✅ Direct mapping with no changes

#### Alternative Format Upload
- ✅ Columns mapped: `timestamp → date`, `sku → product_id`, `qty → sales_quantity`, `unit_price → price`
- ✅ Smart column detection and mapping

#### Minimal Format Upload
- ✅ Columns mapped: `period → date`, `demand → sales_quantity`
- ✅ Auto-generated: `product_id` (PROD_001, PROD_002, etc.), `price` (random values)

#### Custom Format Upload
- ✅ Columns mapped: `day → date`, `item → product_id`, `units → sales_quantity`, `cost → price`
- ✅ Additional columns: `location`, `category` (preserved for reference)

## 📈 Data Quality Features

### Validation Checks
- ✅ No missing values
- ✅ Realistic price ranges (₹150 - ₹60,000)
- ✅ Realistic sales quantities (1-100 units)
- ✅ Proper date formats
- ✅ Unique product IDs
- ✅ Bengaluru-specific locations and categories

### Realistic Patterns
- ✅ Seasonal demand variations
- ✅ Festival impact on sales
- ✅ Weather effect on purchasing behavior
- ✅ Weekend vs weekday patterns
- ✅ Salary cycle effects
- ✅ Dynamic pricing based on demand

## 🔧 Customization

### Modify Product Categories
Edit `dataset_generator.py` and update the `product_categories` dictionary:

```python
self.product_categories = {
    'Your Category': {
        'products': [
            {'name': 'Product Name', 'base_price': 1000, 'price_range': (800, 1200)}
        ],
        'demand_factor': 1.0,
        'seasonality': {'peak_months': [1, 2, 3], 'low_months': [7, 8, 9]}
    }
}
```

### Add New Locations
Update the `locations` list:

```python
self.locations = [
    'Your Location 1',
    'Your Location 2',
    # ... existing locations
]
```

### Modify Events
Update the `events` dictionary:

```python
self.events = {
    '2024-XX-XX': {'name': 'Your Event', 'demand_multiplier': 1.5},
    # ... existing events
}
```

## 📊 Sample Data Analysis

### Quick Test Dataset (620 records)
- **Date Range**: 2024-01-01 to 2024-01-31
- **Price Range**: ₹162 - ₹55,000
- **Products**: Electronics, Fashion, Home & Kitchen, Books
- **Perfect for**: Quick testing and validation

### Full Dataset (2,730 records)
- **Date Range**: 2024-01-01 to 2024-03-31
- **Price Range**: ₹162 - ₹61,000
- **Products**: All categories with realistic variations
- **Perfect for**: Comprehensive testing and analysis

## 🎯 Use Cases

### 1. Testing Flexible Upload
Upload different format files to test the system's column detection capabilities.

### 2. Demand Forecasting
Use the realistic seasonal patterns to test forecasting accuracy.

### 3. Dynamic Pricing
Test pricing algorithms with demand-based price variations.

### 4. Performance Testing
Use large datasets to test system performance and scalability.

### 5. UI/UX Testing
Test the web interface with realistic data volumes and formats.

## 🚀 Next Steps

1. **Upload the generated datasets** to test the flexible CSV processing
2. **Explore the forecasting results** with realistic Bengaluru market data
3. **Analyze dynamic pricing recommendations** based on demand patterns
4. **Test different scenarios** by generating custom datasets
5. **Validate the system's accuracy** with realistic market conditions

---

**🎉 Ready to test your AI-Powered Demand Forecasting and Dynamic Pricing system with realistic Bengaluru e-commerce data!**
