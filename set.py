import numpy as np
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, Input, Output

# -----------------------------
# Generate Sample Data
# -----------------------------
np.random.seed(42)
months = pd.date_range('2023-01-01', periods=12, freq='M').strftime('%b %Y')

products = ['Product A','Product B','Product C','Product D','Product E']
df = pd.DataFrame({
    'Month': np.tile(months, len(products)),
    'Product': np.repeat(products, len(months)),
    'Budget': np.random.randint(5000, 20000, len(months)*len(products)),
    'Actual': np.random.randint(4000, 21000, len(months)*len(products))
})
df['Variance'] = df['Actual'] - df['Budget']

# -----------------------------
# Aggregate KPIs
# -----------------------------
def calculate_kpis(filtered_df):
    actuals = filtered_df['Actual'].sum()
    budget = filtered_df['Budget'].sum()
    variance = actuals - budget
    return actuals, budget, variance

# -----------------------------
# Dash App
# -----------------------------
app = Dash(__name__)
app.title = "Product Budgeting Analysis"

app.layout = html.Div([
    html.H1("Product Budgeting Analysis", style={'textAlign': 'center'}),
    
    # Product selection dropdown
    html.Div([
        html.Label("Select Products:"),
        dcc.Dropdown(
            id='product-dropdown',
            options=[{'label': p, 'value': p} for p in products],
            value=products,
            multi=True
        )
    ], style={'width':'50%', 'margin':'auto'}),
    
    html.Br(),
    
    # KPI Cards
    html.Div(id='kpi-cards', style={'display':'flex', 'justify-content':'space-around'}),
    
    html.Hr(),
    
    # Charts
    html.Div([
        dcc.Graph(id='line-chart', style={'width':'48%', 'display':'inline-block'}),
        dcc.Graph(id='bar-chart', style={'width':'48%', 'display':'inline-block'})
    ]),
    
    # Product Performance Table
    html.Div(id='product-table')
])

# -----------------------------
# Callback
# -----------------------------
@app.callback(
    [Output('kpi-cards','children'),
     Output('line-chart','figure'),
     Output('bar-chart','figure'),
     Output('product-table','children')],
    [Input('product-dropdown','value')]
)
def update_dashboard(selected_products):
    filtered = df[df['Product'].isin(selected_products)]
    
    # KPIs
    actuals, budget, variance = calculate_kpis(filtered)
    kpi_cards = [
        html.Div(f"Actuals: ${actuals:,.0f}", style={'border':'1px solid black','padding':'10px','border-radius':'5px'}),
        html.Div(f"Budget: ${budget:,.0f}", style={'border':'1px solid black','padding':'10px','border-radius':'5px'}),
        html.Div(f"Variance: ${variance:,.0f}", style={'border':'1px solid black','padding':'10px','border-radius':'5px'}),
    ]
    
    # Line Chart: Cumulative Actual vs Budget
    df_line = filtered.groupby('Month')[['Actual','Budget']].sum().cumsum().reset_index()
    line_fig = px.line(df_line, x='Month', y=['Actual','Budget'], title='Cumulative Actual vs Budget')
    
    # Bar Chart: Monthly Actual vs Budget
    df_bar = filtered.groupby('Month')[['Actual','Budget']].sum().reset_index()
    bar_fig = px.bar(df_bar, x='Month', y=['Actual','Budget'], barmode='group', title='Monthly Actual vs Budget')
    
    # Table
    table_df = filtered.groupby('Product')[['Actual','Budget','Variance']].sum().reset_index()
    table_fig = html.Table([
        html.Thead(html.Tr([html.Th(col) for col in table_df.columns])),
        html.Tbody([
            html.Tr([html.Td(table_df.iloc[i][col]) for col in table_df.columns])
            for i in range(len(table_df))
        ])
    ], style={'width':'50%', 'margin':'auto','border':'1px solid black','border-collapse':'collapse'})
    
    return kpi_cards, line_fig, bar_fig, table_fig

# -----------------------------
# Run App
# -----------------------------
if __name__ == "__main__":
    app.run(debug=True)
