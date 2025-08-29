# AI-Powered Demand Forecasting and Dynamic Pricing in E-Commerce

A web portal for demand forecasting and dynamic pricing optimization in e-commerce using machine learning and reinforcement learning techniques.

## Features

- **Demand Forecasting**: Upload historical sales data and get demand predictions using ARIMA and Prophet models
- **Dynamic Pricing**: Receive price recommendations based on demand patterns and market conditions
- **Interactive Visualizations**: Charts and graphs to visualize trends and predictions
- **Flexible Data Upload**: Smart CSV processing that automatically detects and maps columns from any format

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Charts**: Chart.js
- **Styling**: Bootstrap 5
- **ML Models**: ARIMA, Prophet, Simple Linear Regression
- **Data Storage**: CSV files (temporary storage)

## Installation

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**:
   ```bash
   python app.py
   ```

4. **Open your browser** and navigate to:
   ```
   http://localhost:5000
   ```

## Project Structure

```
├── app.py                 # Main Flask application
├── models/
│   ├── demand_forecast.py # Demand forecasting models
│   └── pricing_model.py   # Dynamic pricing logic
├── static/
│   ├── css/
│   │   └── style.css      # Custom styles
│   └── js/
│       └── charts.js      # Chart.js configurations
├── templates/
│   ├── base.html          # Base template
│   ├── index.html         # Home page
│   ├── upload.html        # Data upload page
│   ├── forecast.html      # Forecasting results
│   └── pricing.html       # Dynamic pricing page
├── uploads/               # Temporary storage for uploaded files
└── requirements.txt       # Python dependencies
```

## Usage

1. **Home Page**: Overview of the project and navigation
2. **Upload Data**: Upload CSV files with columns: date, product_id, sales_quantity, price
3. **Forecasting**: View demand predictions with interactive charts
4. **Dynamic Pricing**: See recommended prices based on demand patterns

## Flexible CSV Format

Our AI automatically detects and maps your CSV columns! We support various column names:

### Required Data Types:
- **Date/Time**: `date`, `time`, `timestamp`, `datetime`, `day`, `period`, `month`, `year`
- **Product ID**: `product_id`, `productid`, `product`, `item_id`, `itemid`, `item`, `sku`, `product_code`
- **Quantity/Sales**: `sales_quantity`, `salesquantity`, `quantity`, `qty`, `units`, `volume`, `demand`, `sales`, `amount`
- **Price**: `price`, `cost`, `unit_price`, `unitprice`, `selling_price`, `sellingprice`, `value`

### Example Formats:
```
# Standard Format
date,product_id,sales_quantity,price
2024-01-01,PROD001,10,29.99

# Alternative Format
timestamp,sku,qty,unit_price
2024-01-01,SKU123,10,29.99

# Minimal Format (missing columns auto-generated)
period,demand
2024-01-01,150
```

## Dependencies

- Flask 2.3.3
- pandas 2.0.3
- numpy 1.24.3
- scikit-learn 1.3.0
- matplotlib 3.7.2
- plotly 5.15.0
- prophet 1.1.4
- statsmodels 0.14.0

## License

This project is for educational and demonstration purposes.
