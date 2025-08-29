import pandas as pd
import numpy as np
from datetime import datetime, timedelta
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import StandardScaler
import warnings
warnings.filterwarnings('ignore')

class DynamicPricingModel:
    """
    Dynamic pricing model using multiple approaches:
    1. Rule-based pricing
    2. Simple reinforcement learning
    3. Elasticity-based pricing
    """
    
    def __init__(self):
        self.pricing_rules = {}
        self.elasticity_data = {}
    
    def convert_numpy_types(self, obj):
        """Convert NumPy types to Python native types for JSON serialization"""
        if isinstance(obj, np.integer):
            return int(obj)
        elif isinstance(obj, np.floating):
            # Handle NaN and infinity values
            if np.isnan(obj) or np.isinf(obj):
                return 0.0  # Replace NaN/inf with 0.0
            return float(obj)
        elif isinstance(obj, np.bool_):
            return bool(obj)
        elif isinstance(obj, np.ndarray):
            # Handle NaN values in arrays
            return [self.convert_numpy_types(item) for item in obj.tolist()]
        elif isinstance(obj, dict):
            return {key: self.convert_numpy_types(value) for key, value in obj.items()}
        elif isinstance(obj, list):
            return [self.convert_numpy_types(item) for item in obj]
        elif obj is None or (hasattr(obj, '__str__') and str(obj).lower() == 'nan'):
            return 0.0  # Replace None or string 'nan' with 0.0
        else:
            return obj
    
    def clean_nan_values(self, obj):
        """Recursively clean NaN values from any data structure"""
        if isinstance(obj, dict):
            return {key: self.clean_nan_values(value) for key, value in obj.items()}
        elif isinstance(obj, list):
            return [self.clean_nan_values(item) for item in obj]
        elif isinstance(obj, (int, float)):
            if np.isnan(obj) or np.isinf(obj):
                return 0.0
            return obj
        elif obj is None:
            return 0.0
        elif hasattr(obj, '__str__') and str(obj).lower() == 'nan':
            return 0.0
        else:
            return obj
        
    def calculate_price_elasticity(self, df):
        """Calculate price elasticity of demand"""
        try:
            elasticity_data = {}
            
            for product_id in df['product_id'].unique():
                product_data = df[df['product_id'] == product_id].copy()
                product_data = product_data.sort_values('date')
                
                if len(product_data) < 10:  # Need sufficient data
                    # Generate synthetic elasticity for limited data
                    current_price = product_data['price'].iloc[0]
                    current_quantity = product_data['sales_quantity'].iloc[0]
                    
                    # Create synthetic elasticity based on price and quantity
                    # Higher price with lower quantity = more elastic
                    price_quantity_ratio = current_price / current_quantity if current_quantity > 0 else 1
                    synthetic_elasticity = -1.5 + (price_quantity_ratio * 0.1)  # Base elasticity with variation
                    
                    elasticity_data[product_id] = {
                        'elasticity': synthetic_elasticity,
                        'elasticity_abs': abs(synthetic_elasticity),
                        'is_elastic': abs(synthetic_elasticity) > 1,
                        'price_volatility': 0.0,  # No volatility for single data point
                        'quantity_volatility': 0.0,
                        'synthetic': True
                    }
                    continue
                
                # Calculate price and quantity changes
                price_changes = product_data['price'].pct_change().dropna()
                quantity_changes = product_data['sales_quantity'].pct_change().dropna()
                
                if len(price_changes) < 5:
                    continue
                
                # Calculate elasticity (percentage change in quantity / percentage change in price)
                valid_indices = (price_changes != 0) & (price_changes.notna()) & (quantity_changes.notna())
                
                if valid_indices.sum() < 3:
                    continue
                
                price_changes_valid = price_changes[valid_indices]
                quantity_changes_valid = quantity_changes[valid_indices]
                
                # Calculate elasticity
                elasticity = np.mean(quantity_changes_valid / price_changes_valid)
                
                elasticity_data[product_id] = {
                    'elasticity': elasticity,
                    'elasticity_abs': abs(elasticity),
                    'is_elastic': abs(elasticity) > 1,
                    'price_volatility': product_data['price'].std(),
                    'quantity_volatility': product_data['sales_quantity'].std()
                }
            
            return elasticity_data
            
        except Exception as e:
            print(f"Error calculating price elasticity: {e}")
            return {}
    
    def rule_based_pricing(self, df, forecast_data=None):
        """Rule-based dynamic pricing"""
        try:
            pricing_recommendations = {}
            
            for product_id in df['product_id'].unique():
                product_data = df[df['product_id'] == product_id].copy()
                product_data = product_data.sort_values('date')
                
                if len(product_data) < 7:
                    # Generate synthetic rule-based pricing for limited data
                    current_price = product_data['price'].iloc[0]
                    current_demand = product_data['sales_quantity'].iloc[0]
                    
                    # Simple rule: if demand is high relative to price, increase price
                    # if demand is low relative to price, decrease price
                    demand_price_ratio = current_demand / current_price if current_price > 0 else 1
                    
                    if demand_price_ratio > 1.5:  # High demand relative to price
                        price_adjustment = 0.08  # 8% increase
                        reason = "High demand relative to price"
                    elif demand_price_ratio < 0.5:  # Low demand relative to price
                        price_adjustment = -0.08  # 8% decrease
                        reason = "Low demand relative to price"
                    else:  # Moderate demand
                        price_adjustment = 0.02  # 2% increase
                        reason = "Moderate demand - slight increase"
                    
                    # Calculate new price
                    new_price = current_price * (1 + price_adjustment)
                    
                    pricing_recommendations[product_id] = {
                        'current_price': round(current_price, 2),
                        'recommended_price': round(new_price, 2),
                        'price_change_percent': round(price_adjustment * 100, 2),
                        'reason': reason,
                        'current_demand': current_demand,
                        'avg_demand_7d': round(current_demand, 2),
                        'avg_demand_30d': round(current_demand, 2),
                        'synthetic': True
                    }
                    continue
                
                current_price = product_data['price'].iloc[-1]
                current_demand = product_data['sales_quantity'].iloc[-1]
                
                # Calculate moving averages
                price_ma_7 = product_data['price'].tail(7).mean()
                demand_ma_7 = product_data['sales_quantity'].tail(7).mean()
                demand_ma_30 = product_data['sales_quantity'].tail(30).mean() if len(product_data) >= 30 else demand_ma_7
                
                # Rule 1: High demand, low supply -> Increase price
                if current_demand > demand_ma_7 * 1.2:
                    price_adjustment = 0.05  # 5% increase
                    reason = "High demand detected"
                
                # Rule 2: Low demand, high supply -> Decrease price
                elif current_demand < demand_ma_7 * 0.8:
                    price_adjustment = -0.05  # 5% decrease
                    reason = "Low demand detected"
                
                # Rule 3: Stable demand -> Maintain price with small adjustments
                else:
                    # Small adjustment based on trend
                    if demand_ma_7 > demand_ma_30:
                        price_adjustment = 0.02  # 2% increase
                        reason = "Positive demand trend"
                    elif demand_ma_7 < demand_ma_30:
                        price_adjustment = -0.02  # 2% decrease
                        reason = "Negative demand trend"
                    else:
                        price_adjustment = 0
                        reason = "Stable demand"
                
                # Calculate new price
                new_price = current_price * (1 + price_adjustment)
                
                # Ensure price is within reasonable bounds
                min_price = current_price * 0.7  # 30% minimum
                max_price = current_price * 1.3  # 30% maximum
                new_price = max(min_price, min(max_price, new_price))
                
                pricing_recommendations[product_id] = {
                    'current_price': round(current_price, 2),
                    'recommended_price': round(new_price, 2),
                    'price_change_percent': round(price_adjustment * 100, 2),
                    'reason': reason,
                    'current_demand': current_demand,
                    'avg_demand_7d': round(demand_ma_7, 2),
                    'avg_demand_30d': round(demand_ma_30, 2)
                }
            
            return pricing_recommendations
            
        except Exception as e:
            print(f"Error in rule-based pricing: {e}")
            return {}
    
    def elasticity_based_pricing(self, df, elasticity_data):
        """Pricing based on price elasticity of demand"""
        try:
            pricing_recommendations = {}
            
            for product_id in df['product_id'].unique():
                if product_id not in elasticity_data:
                    # Generate synthetic elasticity-based pricing for products without elasticity data
                    product_data = df[df['product_id'] == product_id].copy()
                    if len(product_data) > 0:
                        current_price = product_data['price'].iloc[0]
                        current_demand = product_data['sales_quantity'].iloc[0]
                        
                        # Create synthetic elasticity
                        price_quantity_ratio = current_price / current_demand if current_demand > 0 else 1
                        synthetic_elasticity = -1.2 + (price_quantity_ratio * 0.05)
                        
                        # Apply elasticity-based pricing logic
                        if abs(synthetic_elasticity) > 1:
                            # Elastic good
                            if synthetic_elasticity < 0:
                                price_adjustment = -0.05  # 5% decrease for elastic goods
                                reason = "Elastic good - price reduction recommended"
                            else:
                                price_adjustment = 0.03  # 3% increase for Giffen goods
                                reason = "Elastic Giffen good - price increase"
                        else:
                            # Inelastic good
                            if synthetic_elasticity < 0:
                                price_adjustment = 0.06  # 6% increase for inelastic goods
                                reason = "Inelastic good - price increase recommended"
                            else:
                                price_adjustment = 0.08  # 8% increase for Giffen goods
                                reason = "Inelastic Giffen good - significant increase"
                        
                        new_price = current_price * (1 + price_adjustment)
                        
                        pricing_recommendations[product_id] = {
                            'current_price': round(current_price, 2),
                            'recommended_price': round(new_price, 2),
                            'price_change_percent': round(price_adjustment * 100, 2),
                            'reason': reason,
                            'elasticity': round(synthetic_elasticity, 3),
                            'elasticity_type': 'Elastic' if abs(synthetic_elasticity) > 1 else 'Inelastic',
                            'current_demand': current_demand,
                            'synthetic': True
                        }
                    continue
                
                product_data = df[df['product_id'] == product_id].copy()
                product_data = product_data.sort_values('date')
                
                current_price = product_data['price'].iloc[-1]
                current_demand = product_data['sales_quantity'].iloc[-1]
                elasticity = elasticity_data[product_id]['elasticity']
                
                # Calculate optimal price based on elasticity
                # For elastic goods (|elasticity| > 1), price changes have large impact on demand
                # For inelastic goods (|elasticity| < 1), price changes have small impact on demand
                
                if abs(elasticity) > 1:
                    # Elastic good - be more conservative with price changes
                    if elasticity < 0:  # Normal good (price increase decreases demand)
                        # If demand is low, decrease price more aggressively
                        if current_demand < product_data['sales_quantity'].mean():
                            price_adjustment = -0.08  # 8% decrease
                            reason = "Elastic good with low demand - aggressive price reduction"
                        else:
                            price_adjustment = -0.03  # 3% decrease
                            reason = "Elastic good - conservative price reduction"
                    else:
                        # Giffen good (price increase increases demand) - rare case
                        price_adjustment = 0.03
                        reason = "Elastic Giffen good - price increase"
                else:
                    # Inelastic good - can be more aggressive with price changes
                    if elasticity < 0:  # Normal good
                        if current_demand < product_data['sales_quantity'].mean():
                            price_adjustment = -0.05  # 5% decrease
                            reason = "Inelastic good with low demand"
                        else:
                            price_adjustment = 0.05  # 5% increase
                            reason = "Inelastic good with good demand - price increase"
                    else:
                        # Giffen good
                        price_adjustment = 0.08
                        reason = "Inelastic Giffen good - significant price increase"
                
                # Calculate new price
                new_price = current_price * (1 + price_adjustment)
                
                # Ensure price is within reasonable bounds
                min_price = current_price * 0.6
                max_price = current_price * 1.4
                new_price = max(min_price, min(max_price, new_price))
                
                pricing_recommendations[product_id] = {
                    'current_price': round(current_price, 2),
                    'recommended_price': round(new_price, 2),
                    'price_change_percent': round(price_adjustment * 100, 2),
                    'reason': reason,
                    'elasticity': round(elasticity, 3),
                    'elasticity_type': 'Elastic' if abs(elasticity) > 1 else 'Inelastic',
                    'current_demand': current_demand
                }
            
            return pricing_recommendations
            
        except Exception as e:
            print(f"Error in elasticity-based pricing: {e}")
            return {}
    
    def seasonal_pricing(self, df):
        """Seasonal pricing adjustments"""
        try:
            seasonal_adjustments = {}
            
            for product_id in df['product_id'].unique():
                product_data = df[df['product_id'] == product_id].copy()
                product_data = product_data.sort_values('date')
                
                # Add seasonal features
                product_data['month'] = product_data['date'].dt.month
                product_data['day_of_week'] = product_data['date'].dt.dayofweek
                
                # Calculate seasonal patterns
                monthly_avg = product_data.groupby('month')['sales_quantity'].mean()
                weekly_avg = product_data.groupby('day_of_week')['sales_quantity'].mean()
                
                current_month = product_data['date'].iloc[-1].month
                current_day = product_data['date'].iloc[-1].dayofweek
                
                # Calculate seasonal factors
                overall_avg = product_data['sales_quantity'].mean()
                monthly_factor = monthly_avg.get(current_month, overall_avg) / overall_avg
                weekly_factor = weekly_avg.get(current_day, overall_avg) / overall_avg
                
                # Seasonal adjustment
                seasonal_adjustment = (monthly_factor + weekly_factor) / 2 - 1
                
                seasonal_adjustments[product_id] = {
                    'monthly_factor': round(monthly_factor, 3),
                    'weekly_factor': round(weekly_factor, 3),
                    'seasonal_adjustment': round(seasonal_adjustment, 3),
                    'current_month': current_month,
                    'current_day': current_day
                }
            
            return seasonal_adjustments
            
        except Exception as e:
            print(f"Error in seasonal pricing: {e}")
            return {}
    
    def generate_pricing_recommendations(self, df):
        """Main method to generate pricing recommendations"""
        try:
            # Calculate price elasticity
            elasticity_data = self.calculate_price_elasticity(df)
            
            # Generate different pricing strategies
            rule_based_prices = self.rule_based_pricing(df)
            elasticity_prices = self.elasticity_based_pricing(df, elasticity_data)
            seasonal_data = self.seasonal_pricing(df)
            
            # Combine recommendations
            combined_recommendations = {}
            
            for product_id in df['product_id'].unique():
                combined_recommendations[product_id] = {
                    'rule_based': rule_based_prices.get(product_id, {}),
                    'elasticity_based': elasticity_prices.get(product_id, {}),
                    'seasonal_data': seasonal_data.get(product_id, {}),
                    'elasticity_info': elasticity_data.get(product_id, {})
                }
                
                # Calculate final recommendation (average of different approaches)
                prices = []
                reasons = []
                
                if product_id in rule_based_prices:
                    prices.append(rule_based_prices[product_id]['recommended_price'])
                    reasons.append(f"Rule-based: {rule_based_prices[product_id]['reason']}")
                
                if product_id in elasticity_prices:
                    prices.append(elasticity_prices[product_id]['recommended_price'])
                    reasons.append(f"Elasticity-based: {elasticity_prices[product_id]['reason']}")
                
                if prices:
                    final_price = sum(prices) / len(prices)
                    combined_recommendations[product_id]['final_recommendation'] = {
                        'recommended_price': round(final_price, 2),
                        'price_range': {
                            'min': round(min(prices), 2),
                            'max': round(max(prices), 2)
                        },
                        'reasons': reasons
                    }
            
            # Summary statistics
            total_products = len(combined_recommendations)
            products_with_recommendations = sum(1 for p in combined_recommendations.values() if 'final_recommendation' in p)
            
            # Convert NumPy types to Python native types for JSON serialization
            results = {
                'pricing_recommendations': combined_recommendations,
                'summary': {
                    'total_products': total_products,
                    'products_with_recommendations': products_with_recommendations,
                    'elasticity_data': elasticity_data,
                    'analysis_date': datetime.now().isoformat()
                }
            }
            
            # Convert NumPy types to Python native types for JSON serialization
            results = self.convert_numpy_types(results)
            
            # Clean any remaining NaN values
            results = self.clean_nan_values(results)
            
            # Final validation - try to serialize to JSON
            try:
                import json
                json.dumps(results)  # Test serialization
            except (TypeError, ValueError) as e:
                print(f"JSON serialization test failed: {e}")
                # Return simplified error response if serialization fails
                return {
                    'error': 'Data processing completed but JSON serialization failed',
                    'pricing_recommendations': {},
                    'summary': {
                        'total_products': total_products,
                        'products_with_recommendations': 0,
                        'elasticity_data': {},
                        'analysis_date': datetime.now().isoformat()
                    }
                }
            
            return results
            
        except Exception as e:
            print(f"Error generating pricing recommendations: {e}")
            return {
                'error': str(e),
                'pricing_recommendations': {},
                'summary': {}
            }
