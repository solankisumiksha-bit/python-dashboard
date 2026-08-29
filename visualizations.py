"""
Visualization Module
Handles creating interactive charts and visualizations
"""

import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import numpy as np
from typing import Dict, List, Any

class DashboardVisualizer:
    """Class for creating interactive visualizations"""
    
    @staticmethod
    def line_chart(df: pd.DataFrame, x: str, y: str, title: str = "Line Chart") -> go.Figure:
        """
        Create an interactive line chart
        
        Args:
            df: DataFrame with data
            x: Column name for x-axis
            y: Column name for y-axis
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = px.line(df, x=x, y=y, title=title, markers=True)
        fig.update_layout(hovermode='x unified', template='plotly_white')
        return fig
    
    @staticmethod
    def bar_chart(df: pd.DataFrame, x: str, y: str, title: str = "Bar Chart") -> go.Figure:
        """
        Create an interactive bar chart
        
        Args:
            df: DataFrame with data
            x: Column name for x-axis
            y: Column name for y-axis
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = px.bar(df, x=x, y=y, title=title)
        fig.update_layout(template='plotly_white')
        return fig
    
    @staticmethod
    def scatter_plot(df: pd.DataFrame, x: str, y: str, size: str = None, 
                    color: str = None, title: str = "Scatter Plot") -> go.Figure:
        """
        Create an interactive scatter plot
        
        Args:
            df: DataFrame with data
            x: Column name for x-axis
            y: Column name for y-axis
            size: Column name for bubble size
            color: Column name for color coding
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = px.scatter(df, x=x, y=y, size=size, color=color, title=title, hover_data=df.columns)
        fig.update_layout(template='plotly_white')
        return fig
    
    @staticmethod
    def pie_chart(df: pd.DataFrame, names: str, values: str, title: str = "Pie Chart") -> go.Figure:
        """
        Create an interactive pie chart
        
        Args:
            df: DataFrame with data
            names: Column name for labels
            values: Column name for values
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = px.pie(df, names=names, values=values, title=title)
        fig.update_layout(template='plotly_white')
        return fig
    
    @staticmethod
    def histogram(df: pd.DataFrame, column: str, nbins: int = 30, title: str = "Histogram") -> go.Figure:
        """
        Create an interactive histogram
        
        Args:
            df: DataFrame with data
            column: Column name for histogram
            nbins: Number of bins
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = px.histogram(df, x=column, nbins=nbins, title=title)
        fig.update_layout(template='plotly_white')
        return fig
    
    @staticmethod
    def box_plot(df: pd.DataFrame, y: str, x: str = None, title: str = "Box Plot") -> go.Figure:
        """
        Create an interactive box plot
        
        Args:
            df: DataFrame with data
            y: Column name for y-axis values
            x: Optional column name for grouping
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = px.box(df, y=y, x=x, title=title)
        fig.update_layout(template='plotly_white')
        return fig
    
    @staticmethod
    def heatmap(df: pd.DataFrame, title: str = "Heatmap") -> go.Figure:
        """
        Create an interactive heatmap (for correlation matrices)
        
        Args:
            df: Correlation matrix DataFrame
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = go.Figure(data=go.Heatmap(
            z=df.values,
            x=df.columns,
            y=df.index,
            colorscale='RdBu'
        ))
        fig.update_layout(title=title, template='plotly_white')
        return fig
    
    @staticmethod
    def multi_line_chart(df: pd.DataFrame, x: str, y_columns: List[str], 
                        title: str = "Multi-Line Chart") -> go.Figure:
        """
        Create a multi-line chart
        
        Args:
            df: DataFrame with data
            x: Column name for x-axis
            y_columns: List of column names for y-axis
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = go.Figure()
        
        for col in y_columns:
            fig.add_trace(go.Scatter(
                x=df[x],
                y=df[col],
                mode='lines+markers',
                name=col
            ))
        
        fig.update_layout(
            title=title,
            xaxis_title=x,
            yaxis_title="Value",
            hovermode='x unified',
            template='plotly_white'
        )
        return fig
    
    @staticmethod
    def gauge_chart(value: float, max_value: float = 100, title: str = "Gauge") -> go.Figure:
        """
        Create a gauge chart
        
        Args:
            value: Current value
            max_value: Maximum value
            title: Chart title
            
        Returns:
            Plotly figure object
        """
        fig = go.Figure(go.Indicator(
            mode="gauge+number",
            value=value,
            title={'text': title},
            domain={'x': [0, 1], 'y': [0, 1]},
            gauge={
                'axis': {'range': [0, max_value]},
                'bar': {'color': "darkblue"},
                'steps': [
                    {'range': [0, max_value*0.5], 'color': "lightgray"},
                    {'range': [max_value*0.5, max_value], 'color': "gray"}
                ],
                'threshold': {
                    'line': {'color': "red", 'width': 4},
                    'thickness': 0.75,
                    'value': max_value*0.9
                }
            }
        ))
        fig.update_layout(template='plotly_white')
        return fig
