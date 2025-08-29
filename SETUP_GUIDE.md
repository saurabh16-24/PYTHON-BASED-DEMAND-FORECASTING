# AI-Powered Demand Forecasting & Dynamic Pricing - Setup Guide

## 🚀 Quick Start

### Prerequisites
- Python 3.8 or higher
- pip (Python package installer)

### Installation Steps

1. **Clone or download the project files**
   ```bash
   # If you have the files locally, navigate to the project directory
   cd "PREDICTION MODEL"
   ```

2. **Install Python dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application**
   ```bash
   python app.py
   ```

4. **Open your browser**
   Navigate to: `http://localhost:5000`

## 📁 Project Structure

```
PREDICTION MODEL/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # Project documentation
├── SETUP_GUIDE.md        # This setup guide
├── test_models.py        # Model testing script
├── sample_data.csv       # Sample data for testing
├── models/
│   ├── __init__.py       # Python package init
│   ├── demand_forecast.py # Demand forecasting models
│   └── pricing_model.py   # Dynamic pricing logic
├── static/
│   ├── css/
│   │   └── style.css     # Custom styles
│   └── js/
│       └── charts.js     # Chart.js configurations
├── templates/
│   ├── base.html         # Base template
│   ├── index.html        # Home page
│   ├── upload.html       # Data upload page
│   ├── forecast.html     # Forecasting results
│   ├── pricing.html      # Dynamic pricing page
│   └── data_list.html    # Dataset management
└── uploads/              # Temporary file storage
```

## 🧪 Testing the Application

### Run Model Tests
```bash
python test_models.py
```

This will test:
- CSV file loading
- Demand forecasting models
- Dynamic pricing models

### Test with Sample Data
1. Start the application: `python app.py`
2. Open browser: `http://localhost:5000`
3. Click "Upload Data"
4. Upload the included `sample_data.csv` file
5. View forecasting and pricing results

## 📊 Features Overview

### 1. Home Page
- Project overview and features
- Technology stack information
- Getting started guide

### 2. Data Upload
- Drag & drop CSV file upload
- Automatic data validation
- Support for multiple products and time periods

### 3. Demand Forecasting
- **Linear Regression Model**: Time series forecasting with features
- **Moving Average Model**: Simple trend-based predictions
- **Trend Analysis**: Growth rate and volatility analysis
- Interactive charts and visualizations

### 4. Dynamic Pricing
- **Rule-based Pricing**: Demand-driven price adjustments
- **Elasticity Analysis**: Price sensitivity calculations
- **Seasonal Adjustments**: Monthly and weekly patterns
- **Combined Recommendations**: Multi-strategy pricing

### 5. Data Management
- View all uploaded datasets
- Access historical analysis results
- Secure temporary storage

## 🔧 Configuration

### Environment Variables (Optional)
```bash
# Set Flask secret key (optional)
export FLASK_SECRET_KEY="your-secret-key-here"

# Set debug mode (optional)
export FLASK_DEBUG=1
```

### Customization Options
- Modify chart colors in `static/js/charts.js`
- Update styling in `static/css/style.css`
- Adjust forecasting parameters in `models/demand_forecast.py`
- Customize pricing rules in `models/pricing_model.py`

## 📈 Data Format Requirements

Your CSV file must contain these columns:
- `date`: Date in YYYY-MM-DD format
- `product_id`: Unique product identifier
- `sales_quantity`: Number of units sold
- `price`: Product price

### Sample Data Format
```csv
date,product_id,sales_quantity,price
2024-01-01,PROD001,10,29.99
2024-01-01,PROD002,15,49.99
2024-01-02,PROD001,12,29.99
2024-01-02,PROD002,18,49.99
```

## 🛠️ Troubleshooting

### Common Issues

1. **Port already in use**
   ```bash
   # Change port in app.py or kill existing process
   lsof -ti:5000 | xargs kill -9
   ```

2. **Missing dependencies**
   ```bash
   # Reinstall requirements
   pip install -r requirements.txt --force-reinstall
   ```

3. **Import errors**
   ```bash
   # Ensure you're in the correct directory
   pwd  # Should show project root
   python -c "import models.demand_forecast"
   ```

4. **Chart.js not loading**
   - Check internet connection (CDN required)
   - Verify browser console for errors

### Performance Tips
- Use smaller datasets for faster processing
- Close other applications to free up memory
- Consider using a production server for large datasets

## 🔒 Security Notes

- Data is stored temporarily in memory
- Files are automatically cleaned up
- No persistent database storage
- For production use, implement proper authentication and data persistence

## 📚 API Endpoints

### Available Endpoints
- `GET /` - Home page
- `GET /upload` - Upload page
- `POST /upload` - File upload
- `GET /forecast/<data_id>` - Forecasting page
- `GET /pricing/<data_id>` - Pricing page
- `GET /data` - Dataset list
- `GET /api/forecast/<data_id>` - Forecast API
- `GET /api/pricing/<data_id>` - Pricing API
- `GET /api/data/<data_id>` - Data API

## 🎯 Next Steps

### For Development
1. Add user authentication
2. Implement database storage
3. Add more ML models (Prophet, LSTM)
4. Create REST API endpoints
5. Add export functionality

### For Production
1. Deploy to cloud platform (Heroku, AWS, etc.)
2. Set up proper logging and monitoring
3. Implement rate limiting
4. Add comprehensive error handling
5. Set up automated testing

## 📞 Support

If you encounter any issues:
1. Check the troubleshooting section above
2. Run the test script: `python test_models.py`
3. Verify your data format matches requirements
4. Check browser console for JavaScript errors

## 🎉 Success!

Your AI-Powered Demand Forecasting and Dynamic Pricing web portal is now ready to use! 

Start by uploading your sales data and explore the powerful insights and recommendations provided by the AI models.
