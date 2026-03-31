# This is the start of the code for the Game Performance Dashboard
import dash # Dash is a Python framework for building analytical web applications
import dash_core_components as dcc # This module contains higher-level components like graphs, dropdowns, etc.
import dash_html_components as html # This module contains HTML components for building the layout of the dashboard
import plotly.express as px # Plotly Express is a high-level interface for creating visualizations
import pandas as pd # Pandas is a powerful data manipulation library
# Load the game performance data from a CSV file
data = pd.read_csv('game_performance_data.csv')
# Create a Dash application
app = dash.Dash(__name__) # Initialize the Dash app
# Define the layout of the dashboard
app.layout = html.Div(children=[]) # The layout will be defined later
# Create a dropdown for selecting the performance metric
metric_dropdown = dcc.Dropdown(
    id= 'metric-dropdown',
    options=[
        {'label': 'Frames Per Second (FPS)', 'value': 'fps'},
        {'label': 'CPU Usage (%)', 'value': 'cpu_usage'},
        {'label': 'GPU Usage (%)', 'value': 'gpu_usage'},
        {'label': 'Memory Usage (GB)', 'value': 'memorey_usage'},
    ]
)
# Add the dropdown to the layout
app.layout.children.append(metric_dropdown)
# Create a graph to display the selected performance metric
performance_graph = dcc.Graph(id='performance-graph')
# Add the graph to the layout
app.layout.children.append(performance_graph)
# Define a callback function to update the graph based on the selected metric
@app.callback(
    dash.dependences.Output('performance-graph', 'figure'), # This specifies that the output of the callback will be the figure property of the performance graph
    dash.dependences.Input('metric-dropdown', 'value') # This specifies that the input of the callback will be the value property of the metric dropdown
)
def update_graph(selected_metric): # This function will be called whenever the selected metric changes
    fig = px.line(data, x='time', y=selected_metric, title=f'{selected_metric} Over Time') # This creates a line graph using Plotly Express, with time on the x-axis and the selected metric on the y-axis
    return fig # This returns the figure to be displayed in the performance graph
# Run the Dash app
if __name__ == '__main__':
    app.run_server(debug=True) # This starts the Dash server and allows you to view the dashboard in your web browser. The debug=True argument enables debug mode, which provides helpful error messages and automatically reloads the app when changes are made to the code.
    