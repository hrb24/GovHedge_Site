import pandas as pd
import plotly.graph_objects as go

# Read the CSV file
df = pd.read_csv('UI/Sample_Data.csv')

# Convert Date column to datetime if it isn't already
df['Date (UTC)'] = pd.to_datetime(df['Date (UTC)'])

# Sort by date to ensure proper line plotting
df = df.sort_values('Date (UTC)')

# Create the interactive line graph using Plotly
fig = go.Figure()

fig.add_trace(go.Scatter(
    x=df['Date (UTC)'],
    y=df['Price'],
    mode='lines',
    name='Price',
    line=dict(color='#1f77b4', width=2),
    hovertemplate='<b>Date:</b> %{x|%Y-%m-%d %H:%M:%S}<br><b>Price:</b> %{y:.2f}<extra></extra>'
))

# Customize the layout to be responsive
fig.update_layout(
    title='Government Shutdown Odds',
    xaxis_title='Date (UTC)',
    yaxis_title='Price',
    hovermode='x unified',
    template='plotly_white',
    autosize=True,  # Enable automatic sizing
    font=dict(size=12),
    margin=dict(l=40, r=40, t=50, b=50)  # Optional: for nicer fit
)

# Save to a responsive HTML file
fig.write_html(
    'UI/Graph_Example.html',
    include_plotlyjs='cdn',  # Load Plotly JS from CDN for faster loading
    full_html=True,
    config={'responsive': True}  # <-- Key line for responsiveness
)

print("Responsive interactive chart saved to 'Graph_Example.html'")