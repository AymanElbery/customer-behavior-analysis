# Customer Behavior Analysis Dashboard

A comprehensive Streamlit web application for analyzing customer behavior patterns and churn prediction. This dashboard provides interactive data visualization and analysis tools to understand customer engagement across various touchpoints.

## Features

- **Data Quality Analysis**: Automated data cleaning and preprocessing
- **Comprehensive Analytics**: Statistical analysis of customer behavior metrics
- **Interactive Visualizations**: Multiple chart types for data exploration
- **Churn Analysis**: Customer retention insights and churn distribution

## Dataset Overview

The application analyzes customer behavior data with the following key metrics:

### Customer Engagement Metrics
- **Account Length**: Duration of customer relationship
- **Session Data**: Desktop and app session counts
- **Transaction History**: Desktop and app transaction volumes
- **Product Interactions**: Detail views, wishlist additions, cart additions

### Behavioral Indicators
- **Session Duration**: Average time spent per session
- **Promotion Engagement**: Clicks on promotional content
- **Average Order Value**: Purchase amount patterns
- **Discount Utilization**: Discount rate per visited products

### Service Metrics
- **Customer Service Calls**: Support interaction frequency
- **Credit Card Information**: Payment method preferences
- **Push Notifications**: Engagement with notifications
- **Churn Status**: Customer retention indicator (target variable)

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd customer-behavior-analysis
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Prepare your data**
   - Ensure your CSV file is placed in the `data/` directory
   - The default expected file is `data/customer_behavior.csv`
   - Data should be semicolon-delimited (`;`)

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Access the dashboard**
   - Open your web browser
   - Navigate to `http://localhost:8501`

## Project Structure

```
customer-behavior-analysis/
│
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                # Project documentation
│
└── data/
    └── customer_behavior.csv # Customer dataset (semicolon-delimited)
```

## Dependencies

```
streamlit==1.39.0
pandas==2.2.3
numpy==1.26.4
matplotlib==3.9.2
seaborn==0.13.2
```

## Dashboard Sections

### 1. Data Quality & Structure
- **Column Standardization**: Automatic column name cleaning and formatting
- **Data Type Conversion**: Proper handling of numerical and categorical variables
- **Missing Value Analysis**: Identification and handling of incomplete data

### 2. Data Analysis
- **Descriptive Statistics**: Summary statistics for all numerical variables
- **Distribution Analysis**: Statistical overview of categorical variables
- **Data Profiling**: Comprehensive data quality assessment

### 3. Data Visualization
- **Histogram Plots**: Distribution analysis for numerical variables
- **Churn Analysis**: Visual representation of customer retention
- **Categorical Analysis**: Bar plots for categorical variable distributions
- **Interactive Charts**: Dynamic visualizations with Streamlit components

## Key Insights

The dashboard helps identify:
- Customer engagement patterns across different channels
- Factors contributing to customer churn
- Behavioral differences between retained and churned customers
- Effectiveness of promotional campaigns
- Customer service impact on retention

## Use Cases

- **Customer Retention Strategy**: Identify at-risk customers
- **Marketing Optimization**: Understand campaign effectiveness
- **Product Development**: Analyze user interaction patterns
- **Customer Service**: Improve support based on usage patterns
- **Business Intelligence**: Data-driven decision making

## Configuration

### Data Format Requirements
- **Delimiter**: Semicolon (`;`)
- **Encoding**: UTF-8
- **Required Columns**: All columns as shown in the sample dataset
- **Numerical Columns**: Use comma (`,`) as decimal separator for European format

### Customization Options
- Modify `load_data()` function to change data source
- Adjust visualization parameters in the plotting functions
- Update page configuration in `st.set_page_config()`

## Deployment

### Local Development
```bash
streamlit run app.py
```

### Production Deployment
- **Streamlit Cloud**: Connect your GitHub repository

## Data Preprocessing

The application automatically handles:
- Column name standardization (lowercase, underscore-separated)
- Data type conversion for numerical columns
- Decimal separator handling (comma to period conversion)
- Categorical variable encoding

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For questions, suggestions, or support, please open an issue in the repository.

---

**Built with ❤️ using Streamlit, Pandas, and Matplotlib**