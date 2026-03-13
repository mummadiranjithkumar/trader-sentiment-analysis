# Bitcoin Market Sentiment vs Trader Behavior Analysis

A comprehensive data science project analyzing the relationship between Bitcoin market sentiment (Fear vs Greed) and trader performance using Hyperliquid historical trading data.

## 🎯 Project Overview

This project explores how trader behavior and profitability change under different market sentiment conditions and uncovers insights that could inform smarter trading strategies. By analyzing historical trading data alongside market sentiment indicators, we identify patterns that can help optimize trading performance.

## 📊 Datasets

### Dataset 1: Bitcoin Fear & Greed Index
- **Columns**: Date, Classification (Fear/Greed)
- **Period**: January 2023
- **Source**: Market sentiment indicators
- **Purpose**: Provide daily market sentiment classification

### Dataset 2: Historical Trader Data from Hyperliquid
- **Columns**: account, symbol, execution_price, size, side, time, start_position, event, closedPnL, leverage
- **Period**: January 2023
- **Source**: Hyperliquid exchange
- **Purpose**: Detailed trade execution data

## 🏗️ Project Structure

```
trader_sentiment_analysis/
├── data/
│   ├── fear_greed_index.csv          # Daily sentiment data
│   └── hyperliquid_trades.csv       # Historical trading data
├── notebooks/
│   └── trader_sentiment_analysis.ipynb  # Main analysis notebook
├── src/
│   └── (Python modules for utilities)
├── visualizations/
│   ├── sentiment_analysis_dashboard.png
│   └── detailed_analysis.png
├── report.md                        # Comprehensive analysis report
└── README.md                        # This file
```

## 🔍 Analysis Objectives

1. **Data Loading & Cleaning**: Load, clean, and preprocess both datasets
2. **Data Merging**: Combine trader data with sentiment indicators
3. **Exploratory Analysis**: Calculate key performance metrics
4. **Sentiment Analysis**: Compare Fear vs Greed period performance
5. **Trader Performance**: Analyze individual trader metrics
6. **Top Trader Analysis**: Identify and analyze best performers
7. **Behavioral Analysis**: Compare profitable vs losing traders
8. **Visualizations**: Create comprehensive charts and dashboards
9. **Insights Generation**: Extract actionable insights
10. **Strategy Recommendations**: Develop data-driven trading strategies

## 🛠️ Technologies Used

- **Python 3.8+**: Core programming language
- **Pandas**: Data manipulation and analysis
- **NumPy**: Numerical computations
- **Matplotlib**: Data visualization
- **Seaborn**: Statistical data visualization
- **Jupyter Notebook**: Interactive analysis environment

## 📈 Key Findings

### Performance Highlights
- **Total Trades Analyzed**: 100
- **Unique Traders**: 4
- **Overall Win Rate**: 68.0%
- **Total PnL**: $4,570.00

### Sentiment Impact
- **Greed periods**: 37.7% higher average PnL than Fear periods
- **Win Rate**: 72.0% in Greed vs 64.0% in Fear periods
- **Leverage**: More conservative during Greed periods (3.1x vs 3.2x)

### Trader Behavior
- **Profitable traders**: Use lower leverage (3.1x vs 3.5x)
- **Win rate difference**: 72.5% vs 45.0% (profitable vs losing)
- **Trade frequency**: Similar across both groups

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Jupyter Notebook
- Required Python packages (see requirements below)

### Installation

1. **Clone the repository** (if using version control):
```bash
git clone <repository-url>
cd trader_sentiment_analysis
```

2. **Install required packages**:
```bash
pip install pandas numpy matplotlib seaborn jupyter
```

3. **Launch Jupyter Notebook**:
```bash
jupyter notebook notebooks/trader_sentiment_analysis.ipynb
```

### Data Setup
The datasets are already included in the `data/` directory:
- `fear_greed_index.csv`: Daily sentiment classifications
- `hyperliquid_trades.csv`: Historical trading data

## 📊 Analysis Workflow

### 1. Data Loading
```python
import pandas as pd
fear_greed_df = pd.read_csv('../data/fear_greed_index.csv')
trades_df = pd.read_csv('../data/hyperliquid_trades.csv')
```

### 2. Data Cleaning
- Convert time columns to datetime
- Extract dates from timestamps
- Handle missing values
- Ensure consistent date formats

### 3. Data Merging
```python
merged_df = trades_df.merge(
    fear_greed_df, 
    left_on='trade_date', 
    right_on='Date', 
    how='left'
)
```

### 4. Analysis & Visualization
- Sentiment-based performance comparison
- Trader-level metrics calculation
- Statistical analysis
- Comprehensive visualizations

## 📋 Key Metrics Tracked

### Trade-Level Metrics
- **PnL**: Profit and loss per trade
- **Leverage**: Average leverage used
- **Trade Size**: Position size in BTC
- **Win Rate**: Percentage of profitable trades

### Trader-Level Metrics
- **Total PnL**: Cumulative profitability
- **Average PnL**: Mean profit per trade
- **Trade Count**: Total number of trades
- **Win Rate**: Overall success percentage

### Sentiment-Level Metrics
- **Average PnL by Sentiment**: Performance in Fear vs Greed
- **Win Rate by Sentiment**: Success rates across conditions
- **Leverage Usage**: Risk management patterns
- **Trade Volume**: Activity levels by sentiment

## 🎨 Visualizations

The project generates comprehensive visualizations:

1. **Sentiment Analysis Dashboard**
   - PnL distribution by sentiment
   - Leverage distribution by sentiment
   - Trade volume comparison
   - Win rate analysis
   - Top trader performance
   - Profitable vs losing comparison

2. **Detailed Analysis Charts**
   - PnL distribution histograms
   - Leverage vs PnL scatter plots
   - Trade size distributions
   - Cumulative PnL over time

## 💡 Strategy Recommendations

Based on the analysis findings:

### 1. Sentiment-Based Position Sizing
- Increase positions by 20-30% during Greed periods
- Maintain conservative sizing during Fear periods

### 2. Conservative Leverage Management
- Target leverage between 2.5x - 3.0x
- Avoid leverage above 4.0x

### 3. Quality-Focused Trading
- Prioritize high-probability setups
- Maintain minimum 65% win rate
- Focus on risk-reward ratios ≥ 1:1.5

### 4. Sentiment-Specific Strategies
- **Greed periods**: Momentum-based approaches
- **Fear periods**: Defensive, mean-reversion strategies

## 📄 Reports

- **Comprehensive Analysis Report**: `report.md`
  - Executive summary
  - Detailed findings
  - Strategy recommendations
  - Implementation roadmap

## 🔬 Methodology

### Data Processing Pipeline
1. **Loading**: Import raw CSV files
2. **Cleaning**: Handle missing values, convert data types
3. **Merging**: Combine datasets on date fields
4. **Analysis**: Calculate performance metrics
5. **Visualization**: Create charts and dashboards
6. **Insights**: Extract actionable conclusions

### Statistical Approach
- Descriptive statistics for all key metrics
- Comparative analysis across sentiment conditions
- Trader-level performance segmentation
- Behavioral pattern identification

## 🚨 Limitations

### Sample Size
- 100 trades over 31-day period
- 4 unique traders
- Limited to January 2023 data

### Market Conditions
- Specific to January 2023 market environment
- May not generalize to different market cycles
- Requires validation with larger datasets

### Trader Sample
- Small sample may not represent broader market
- Individual skill levels vary significantly
- Results influenced by specific trading styles

## 🔄 Future Enhancements

### Data Expansion
- Include longer time periods
- Add more traders and exchanges
- Incorporate additional sentiment indicators

### Advanced Analysis
- Machine learning models for prediction
- Real-time sentiment analysis
- Automated strategy optimization

### Tool Development
- Interactive dashboard for monitoring
- Alert system for sentiment changes
- Performance tracking tools

## 📞 Contact & Support

For questions about this analysis or to discuss collaboration opportunities:

- **Project Repository**: Available upon request
- **Documentation**: See `report.md` for detailed findings
- **Data Sources**: Fear & Greed Index, Hyperliquid exchange data

## 📄 License

This project is for educational and research purposes. Please cite appropriately if used in academic or commercial applications.

## 🙏 Acknowledgments

- Fear & Greed Index data providers
- Hyperliquid exchange for historical trading data
- Open-source data science community

---

**Project Completed**: March 14, 2026  
**Analysis Period**: January 1-31, 2023  
**Last Updated**: March 14, 2026
