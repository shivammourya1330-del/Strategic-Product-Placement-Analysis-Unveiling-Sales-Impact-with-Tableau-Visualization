import sqlite3
import pandas as pd
import json
import plotly
import plotly.express as px

DB_PATH = 'sales_data.db'

def get_data():
    try:
        conn = sqlite3.connect(DB_PATH)
        df = pd.read_sql_query("SELECT * FROM retail_sales", conn)
        conn.close()
        return df
    except sqlite3.OperationalError:
        return None

def generate_dashboard_charts():
    df = get_data()
    if df is None or df.empty:
        return None

    charts = {}

    # Define a custom color palette
    custom_colors = ['#4361ee', '#3a0ca3', '#f72585', '#7209b7', '#4cc9f0', '#ffb703', '#fb8500']
    
    # 1. Sales Volume by Product Position (Bar)
    position_sales = df.groupby('Product Position')['Sales Volume'].sum().reset_index()
    fig1 = px.bar(position_sales, x='Product Position', y='Sales Volume', title='Sales by Product Position', color='Product Position', color_discrete_sequence=custom_colors, template="plotly_white")
    fig1.update_traces(marker_line_width=1.5, opacity=0.9, marker_line_color='black')
    fig1.update_layout(title_font_size=20, title_font_family="Inter", margin=dict(t=60, b=40, l=40, r=40))
    charts['sales_by_position'] = json.dumps(fig1, cls=plotly.utils.PlotlyJSONEncoder)

    # 2. Sales Volume by Product Category (Pie)
    category_sales = df.groupby('Product Category')['Sales Volume'].sum().reset_index()
    fig2 = px.pie(category_sales, names='Product Category', values='Sales Volume', title='Sales by Product Category', hole=0.4, color_discrete_sequence=custom_colors, template="plotly_white")
    fig2.update_traces(textposition='inside', textinfo='percent+label', marker=dict(line=dict(color='#FFFFFF', width=2)))
    fig2.update_layout(title_font_size=20, title_font_family="Inter", showlegend=False)
    charts['sales_by_category'] = json.dumps(fig2, cls=plotly.utils.PlotlyJSONEncoder)

    # 3. Price vs Competitor Price (Scatter)
    fig3 = px.scatter(df, x='Competitor Price', y='Price', color='Product Category', title='Strategic Pricing vs Competitors', hover_data=['Product ID'], color_discrete_sequence=custom_colors, template="plotly_white")
    fig3.update_traces(marker=dict(size=10, opacity=0.8, line=dict(width=1, color='DarkSlateGrey')))
    fig3.update_layout(title_font_size=20, title_font_family="Inter", xaxis_title="Competitor Average Price ($)", yaxis_title="Our Price ($)")
    charts['price_vs_competitor'] = json.dumps(fig3, cls=plotly.utils.PlotlyJSONEncoder)

    # 4. Promotion Impact on Sales (Bar)
    promo_sales = df.groupby('Promotion')['Sales Volume'].mean().reset_index()
    promo_sales['Promotion'] = promo_sales['Promotion'].apply(lambda x: 'Active Promotion' if x else 'No Promotion')
    fig4 = px.bar(promo_sales, x='Promotion', y='Sales Volume', title='Average Sales Lift by Promotions', color='Promotion', color_discrete_sequence=['#4cc9f0', '#f72585'], template="plotly_white")
    fig4.update_traces(marker_line_width=1.5, opacity=0.9, marker_line_color='black')
    fig4.update_layout(title_font_size=20, title_font_family="Inter")
    charts['promotion_impact'] = json.dumps(fig4, cls=plotly.utils.PlotlyJSONEncoder)

    # 5. Foot Traffic vs Sales Volume (Box)
    fig5 = px.box(df, x='Foot Traffic', y='Sales Volume', color='Foot Traffic', title='Foot Traffic Impact Distribution', color_discrete_sequence=custom_colors, template="plotly_white")
    fig5.update_layout(title_font_size=20, title_font_family="Inter")
    fig5.update_traces(boxpoints='all', jitter=0.3, pointpos=-1.8)
    charts['traffic_impact'] = json.dumps(fig5, cls=plotly.utils.PlotlyJSONEncoder)

    # 6. Consumer Demographics Purchase Behavior (Bar)
    demo_sales = df.groupby('Consumer Demographics')['Sales Volume'].sum().reset_index()
    fig6 = px.bar(demo_sales, x='Consumer Demographics', y='Sales Volume', title='Sales Volume by Demographic Segment', color='Consumer Demographics', color_discrete_sequence=custom_colors, template="plotly_white")
    fig6.update_traces(marker_line_width=1.5, opacity=0.9, marker_line_color='black')
    fig6.update_layout(title_font_size=20, title_font_family="Inter")
    charts['demographics'] = json.dumps(fig6, cls=plotly.utils.PlotlyJSONEncoder)

    # 7. Seasonal vs Non-Seasonal Sales (Bar)
    seasonal_sales = df.groupby('Seasonal')['Sales Volume'].sum().reset_index()
    seasonal_sales['Seasonal'] = seasonal_sales['Seasonal'].apply(lambda x: 'In-Season' if x else 'Off-Season')
    fig7 = px.bar(seasonal_sales, x='Seasonal', y='Sales Volume', title='Seasonal Performance Split', color='Seasonal', color_discrete_sequence=['#ffb703', '#3a0ca3'], template="plotly_white")
    fig7.update_traces(marker_line_width=1.5, opacity=0.9, marker_line_color='black')
    fig7.update_layout(title_font_size=20, title_font_family="Inter")
    charts['seasonal'] = json.dumps(fig7, cls=plotly.utils.PlotlyJSONEncoder)

    # 8. Top 10 Highest Selling Products (Horizontal Bar)
    top10 = df.groupby('Product ID')['Sales Volume'].sum().reset_index().nlargest(10, 'Sales Volume')
    fig8 = px.bar(top10, x='Sales Volume', y='Product ID', orientation='h', title='Top 10 Flagship Products', color='Sales Volume', color_continuous_scale='Bluered', template="plotly_white").update_yaxes(categoryorder="total ascending")
    fig8.update_layout(title_font_size=20, title_font_family="Inter")
    charts['top_10'] = json.dumps(fig8, cls=plotly.utils.PlotlyJSONEncoder)

    return charts

def generate_story_charts():
    # We can reuse the same functions and structure them for the story scenes
    charts = generate_dashboard_charts()
    return charts
