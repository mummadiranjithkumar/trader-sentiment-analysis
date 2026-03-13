"""
Data utility functions for the Bitcoin Market Sentiment vs Trader Behavior Analysis project.
"""

import pandas as pd
import numpy as np
from datetime import datetime


def load_data(fear_greed_path, trades_path):
    """
    Load and initialize the datasets.
    
    Parameters:
    -----------
    fear_greed_path : str
        Path to the Fear & Greed Index CSV file
    trades_path : str
        Path to the Hyperliquid trades CSV file
    
    Returns:
    --------
    tuple
        (fear_greed_df, trades_df) DataFrames
    """
    fear_greed_df = pd.read_csv(fear_greed_path)
    trades_df = pd.read_csv(trades_path)
    
    return fear_greed_df, trades_df


def clean_data(fear_greed_df, trades_df):
    """
    Clean and preprocess the datasets.
    
    Parameters:
    -----------
    fear_greed_df : pd.DataFrame
        Fear & Greed Index data
    trades_df : pd.DataFrame
        Trading data
    
    Returns:
    --------
    tuple
        (cleaned_fear_greed_df, cleaned_trades_df) DataFrames
    """
    # Convert date columns to datetime
    fear_greed_df['Date'] = pd.to_datetime(fear_greed_df['Date'])
    trades_df['time'] = pd.to_datetime(trades_df['time'])
    
    # Extract date from trade timestamp
    trades_df['trade_date'] = trades_df['time'].dt.date
    trades_df['trade_date'] = pd.to_datetime(trades_df['trade_date'])
    
    # Handle missing values if any
    fear_greed_df = fear_greed_df.dropna()
    trades_df = trades_df.dropna()
    
    return fear_greed_df, trades_df


def merge_data(trades_df, fear_greed_df):
    """
    Merge trading data with sentiment data.
    
    Parameters:
    -----------
    trades_df : pd.DataFrame
        Trading data
    fear_greed_df : pd.DataFrame
        Fear & Greed Index data
    
    Returns:
    --------
    pd.DataFrame
        Merged dataset with sentiment labels
    """
    merged_df = trades_df.merge(
        fear_greed_df, 
        left_on='trade_date', 
        right_on='Date', 
        how='left'
    )
    
    # Remove trades without sentiment data
    merged_df = merged_df.dropna(subset=['Classification'])
    
    return merged_df


def calculate_basic_metrics(df):
    """
    Calculate basic trading metrics.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Merged trading dataset
    
    Returns:
    --------
    dict
        Dictionary containing basic metrics
    """
    metrics = {
        'total_trades': len(df),
        'unique_traders': df['account'].nunique(),
        'total_pnl': df['closedPnL'].sum(),
        'avg_pnl': df['closedPnL'].mean(),
        'median_pnl': df['closedPnL'].median(),
        'win_rate': (df['closedPnL'] > 0).mean() * 100,
        'avg_leverage': df['leverage'].mean(),
        'avg_trade_size': df['size'].mean()
    }
    
    return metrics


def sentiment_analysis(df):
    """
    Perform sentiment-based analysis.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Merged trading dataset
    
    Returns:
    --------
    pd.DataFrame
        Sentiment analysis results
    """
    sentiment_metrics = df.groupby('Classification').agg({
        'closedPnL': ['mean', 'median', 'sum', 'count'],
        'leverage': 'mean',
        'size': 'mean'
    }).round(2)
    
    # Flatten column names
    sentiment_metrics.columns = ['Avg PnL', 'Median PnL', 'Total PnL', 'Trade Count', 'Avg Leverage', 'Avg Size']
    
    # Add win rates
    win_rates = df.groupby('Classification').apply(lambda x: (x['closedPnL'] > 0).mean() * 100)
    sentiment_metrics['Win Rate (%)'] = win_rates.round(2)
    
    return sentiment_metrics


def trader_performance_analysis(df):
    """
    Analyze individual trader performance.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Merged trading dataset
    
    Returns:
    --------
    pd.DataFrame
        Trader performance metrics
    """
    trader_metrics = df.groupby('account').agg({
        'closedPnL': ['sum', 'mean', 'count'],
        'leverage': 'mean',
        'size': 'mean',
        'Classification': lambda x: x.mode().iloc[0] if len(x.mode()) > 0 else 'Unknown'
    }).round(2)
    
    # Flatten column names
    trader_metrics.columns = ['Total PnL', 'Avg PnL', 'Trade Count', 'Avg Leverage', 'Avg Size', 'Primary Sentiment']
    
    # Calculate win rate for each trader
    win_rates = df.groupby('account').apply(lambda x: (x['closedPnL'] > 0).mean() * 100)
    trader_metrics['Win Rate (%)'] = win_rates.round(2)
    
    return trader_metrics


def classify_traders(trader_metrics):
    """
    Classify traders as profitable or losing.
    
    Parameters:
    -----------
    trader_metrics : pd.DataFrame
        Trader performance metrics
    
    Returns:
    --------
    tuple
        (profitable_traders, losing_traders) DataFrames
    """
    profitable_traders = trader_metrics[trader_metrics['Total PnL'] > 0]
    losing_traders = trader_metrics[trader_metrics['Total PnL'] <= 0]
    
    return profitable_traders, losing_traders


def generate_insights(df, sentiment_metrics, profitable_traders, losing_traders):
    """
    Generate key insights from the analysis.
    
    Parameters:
    -----------
    df : pd.DataFrame
        Merged trading dataset
    sentiment_metrics : pd.DataFrame
        Sentiment analysis results
    profitable_traders : pd.DataFrame
        Profitable trader metrics
    losing_traders : pd.DataFrame
        Losing trader metrics
    
    Returns:
    --------
    list
        List of insights
    """
    insights = []
    
    # Sentiment impact on profitability
    if 'Fear' in sentiment_metrics.index and 'Greed' in sentiment_metrics.index:
        fear_avg_pnl = sentiment_metrics.loc['Fear', 'Avg PnL']
        greed_avg_pnl = sentiment_metrics.loc['Greed', 'Avg PnL']
        pnl_difference = greed_avg_pnl - fear_avg_pnl
        insights.append(f"Greed periods show ${pnl_difference:.2f} higher average PnL per trade compared to Fear periods.")
    
    # Leverage usage patterns
    fear_avg_leverage = df[df['Classification'] == 'Fear']['leverage'].mean()
    greed_avg_leverage = df[df['Classification'] == 'Greed']['leverage'].mean()
    higher_leverage_sentiment = 'Fear' if fear_avg_leverage > greed_avg_leverage else 'Greed'
    insights.append(f"{higher_leverage_sentiment} periods show higher average leverage usage.")
    
    # Win rate differences
    fear_win_rate = (df[df['Classification'] == 'Fear']['closedPnL'] > 0).mean() * 100
    greed_win_rate = (df[df['Classification'] == 'Greed']['closedPnL'] > 0).mean() * 100
    higher_win_rate_sentiment = 'Fear' if fear_win_rate > greed_win_rate else 'Greed'
    insights.append(f"{higher_win_rate_sentiment} periods show higher win rates.")
    
    # Profitable trader characteristics
    if len(profitable_traders) > 0 and len(losing_traders) > 0:
        profitable_avg_leverage = profitable_traders['Avg Leverage'].mean()
        losing_avg_leverage = losing_traders['Avg Leverage'].mean()
        leverage_comparison = "lower" if profitable_avg_leverage < losing_avg_leverage else "higher"
        insights.append(f"Profitable traders use {leverage_comparison} average leverage than losing traders.")
    
    return insights


if __name__ == "__main__":
    print("Data utilities module for Bitcoin Market Sentiment Analysis")
    print("Use this module for data loading, cleaning, and analysis functions.")
