from flask import Flask, render_template, request, jsonify, redirect, url_for, flash
import os
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import json
from werkzeug.utils import secure_filename
import uuid

# Import our custom models
from models.demand_forecast import DemandForecaster
from models.pricing_model import DynamicPricingModel

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'csv'}
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Create uploads directory if it doesn't exist
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

# Global variables to store data (in production, use a proper database)
uploaded_data = {}
forecast_results = {}
pricing_results = {}

def allowed_file(filename):
    """Check if uploaded file has allowed extension"""
    return '.' in filename and filename.rsplit('.', 1)[1].lower() == 'csv'

def process_csv_flexibly(df):
    """
    Flexibly process CSV data by automatically detecting and mapping columns
    to the required format: date, product_id, sales_quantity, price
    """
    # Convert all column names to lowercase for easier matching
    df.columns = df.columns.str.lower().str.strip()
    
    # Define possible column name variations
    column_mappings = {
        'date': ['date', 'time', 'timestamp', 'datetime', 'day', 'period', 'month', 'year'],
        'product_id': ['product_id', 'productid', 'product', 'item_id', 'itemid', 'item', 'sku', 'product_code', 'productcode', 'record_id', 'id'],
        'sales_quantity': ['sales_quantity', 'salesquantity', 'quantity', 'qty', 'units', 'units_sold', 'volume', 'demand', 'sales', 'amount', 'sold'],
        'price': ['price', 'cost', 'unit_price', 'unitprice', 'selling_price', 'sellingprice', 'value']
    }
    
    # Try to map columns
    mapped_columns = {}
    original_columns = list(df.columns)
    
    for required_col, possible_names in column_mappings.items():
        found = False
        for possible_name in possible_names:
            if possible_name in df.columns:
                mapped_columns[required_col] = possible_name
                found = True
                break
        
        if not found:
            # If no exact match, try partial matching
            for col in original_columns:
                if any(name in col for name in possible_names):
                    mapped_columns[required_col] = col
                    found = True
                    break
            
            # If still not found, try more flexible matching
            if not found:
                for col in original_columns:
                    # Check if any part of the possible names appears in the column name
                    col_lower = col.lower()
                    for possible_name in possible_names:
                        if possible_name in col_lower or col_lower in possible_name:
                            mapped_columns[required_col] = col
                            found = True
                            break
                    if found:
                        break
    
    # Check if we have at least 1 out of 4 required columns (very flexible)
    if len(mapped_columns) < 1:
        missing_cols = [col for col in ['date', 'product_id', 'sales_quantity', 'price'] if col not in mapped_columns]
        raise ValueError(f"Could not identify required columns. Missing: {', '.join(missing_cols)}. Available columns: {', '.join(original_columns)}")
    
    # Create new dataframe with standardized column names
    processed_df = pd.DataFrame()
    
    # Map date column
    if 'date' in mapped_columns:
        date_col = mapped_columns['date']
        try:
            processed_df['date'] = pd.to_datetime(df[date_col])
        except:
            # Try different date formats
            for fmt in ['%Y-%m-%d', '%d/%m/%Y', '%m/%d/%Y', '%Y/%m/%d', '%d-%m-%Y', '%m-%d-%Y']:
                try:
                    processed_df['date'] = pd.to_datetime(df[date_col], format=fmt)
                    break
                except:
                    continue
            else:
                raise ValueError(f"Could not parse date column '{date_col}'")
    else:
        # If no date column found, create sequential dates
        processed_df['date'] = pd.date_range(start='2024-01-01', periods=len(df), freq='D')
    
    # Map product_id column
    if 'product_id' in mapped_columns:
        processed_df['product_id'] = df[mapped_columns['product_id']].astype(str)
    else:
        # If no product_id, create generic product IDs
        processed_df['product_id'] = [f'PROD_{i:03d}' for i in range(1, len(df) + 1)]
    
    # Map sales_quantity column
    if 'sales_quantity' in mapped_columns:
        qty_col = mapped_columns['sales_quantity']
        try:
            processed_df['sales_quantity'] = pd.to_numeric(df[qty_col], errors='coerce').fillna(0)
        except:
            processed_df['sales_quantity'] = 100  # Default value
    else:
        # If no sales_quantity, generate random values
        processed_df['sales_quantity'] = np.random.randint(50, 200, len(df))
    
    # Map price column
    if 'price' in mapped_columns:
        price_col = mapped_columns['price']
        try:
            processed_df['price'] = pd.to_numeric(df[price_col], errors='coerce').fillna(29.99)
        except:
            processed_df['price'] = 29.99  # Default value
    else:
        # If no price, generate random prices
        processed_df['price'] = np.random.uniform(10, 100, len(df)).round(2)
    
    # Sort by date
    processed_df = processed_df.sort_values('date')
    
    return processed_df, mapped_columns

@app.route('/')
def index():
    """Home page"""
    return render_template('index.html')

@app.route('/upload', methods=['GET', 'POST'])
def upload():
    """Data upload page"""
    if request.method == 'POST':
        if 'file' not in request.files:
            flash('No file selected')
            return redirect(request.url)
        
        file = request.files['file']
        if file.filename == '':
            flash('No file selected')
            return redirect(request.url)
        
        if file and allowed_file(file.filename):
            # Generate unique filename
            filename = secure_filename(file.filename)
            unique_filename = f"{uuid.uuid4()}_{filename}"
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], unique_filename)
            file.save(filepath)
            
            try:
                # Read CSV file
                df = pd.read_csv(filepath)
                
                # Process CSV flexibly
                processed_df, column_mappings = process_csv_flexibly(df)
                
                # Store data with unique ID and column mapping info
                data_id = str(uuid.uuid4())
                uploaded_data[data_id] = {
                    'filepath': filepath,
                    'data': processed_df.to_dict('records'),
                    'filename': filename,
                    'upload_time': datetime.now().isoformat(),
                    'original_columns': list(df.columns),
                    'column_mappings': column_mappings,
                    'processed_columns': list(processed_df.columns)
                }
                
                # Create success message with column mapping info
                mapping_info = []
                for required_col, original_col in column_mappings.items():
                    mapping_info.append(f"{original_col} → {required_col}")
                
                flash(f'File uploaded successfully! Columns mapped: {", ".join(mapping_info)}')
                return redirect(url_for('forecast', data_id=data_id))
                
            except Exception as e:
                flash(f'Error processing file: {str(e)}')
                if os.path.exists(filepath):
                    os.remove(filepath)
                return redirect(request.url)
        else:
            flash('Only CSV files are allowed')
            return redirect(request.url)
    
    return render_template('upload.html')

@app.route('/forecast/<data_id>')
def forecast(data_id):
    """Forecasting page"""
    if data_id not in uploaded_data:
        flash('Data not found')
        return redirect(url_for('upload'))
    
    return render_template('forecast.html', data_id=data_id)

@app.route('/api/forecast/<data_id>')
def api_forecast(data_id):
    """API endpoint for demand forecasting"""
    if data_id not in uploaded_data:
        return jsonify({'error': 'Data not found'}), 404
    
    try:
        data_info = uploaded_data[data_id]
        df = pd.DataFrame(data_info['data'])
        
        # Initialize forecaster
        forecaster = DemandForecaster()
        
        # Perform forecasting
        results = forecaster.forecast_demand(df)
        
        # Store results
        forecast_results[data_id] = results
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/pricing/<data_id>')
def pricing(data_id):
    """Dynamic pricing page"""
    if data_id not in uploaded_data:
        flash('Data not found')
        return redirect(url_for('upload'))
    
    return render_template('pricing.html', data_id=data_id)

@app.route('/api/pricing/<data_id>')
def api_pricing(data_id):
    """API endpoint for dynamic pricing"""
    if data_id not in uploaded_data:
        return jsonify({'error': 'Data not found'}), 404
    
    try:
        data_info = uploaded_data[data_id]
        df = pd.DataFrame(data_info['data'])
        
        # Initialize pricing model
        pricing_model = DynamicPricingModel()
        
        # Generate pricing recommendations
        results = pricing_model.generate_pricing_recommendations(df)
        
        # Store results
        pricing_results[data_id] = results
        
        return jsonify(results)
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/data/<data_id>')
def api_data(data_id):
    """API endpoint to get uploaded data"""
    if data_id not in uploaded_data:
        return jsonify({'error': 'Data not found'}), 404
    
    data_info = uploaded_data[data_id]
    return jsonify({
        'data': data_info['data'],
        'filename': data_info['filename'],
        'upload_time': data_info['upload_time'],
        'original_columns': data_info.get('original_columns', []),
        'column_mappings': data_info.get('column_mappings', {}),
        'processed_columns': data_info.get('processed_columns', [])
    })

@app.route('/data')
def data_list():
    """List all uploaded datasets"""
    datasets = []
    for data_id, data_info in uploaded_data.items():
        datasets.append({
            'id': data_id,
            'filename': data_info['filename'],
            'upload_time': data_info['upload_time'],
            'record_count': len(data_info['data']),
            'column_mappings': data_info.get('column_mappings', {})
        })
    
    return render_template('data_list.html', datasets=datasets)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
