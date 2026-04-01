# This is the start of the code for the Game Performance Dashboard
import dash # Dash is a Python framework for building analytical web applications
from dash import dcc, html, Input, Output # dcc is Dash Core Components, which includes components like dropdowns and graphs; html is used for creating HTML elements in the layout
import plotly.express as px # Plotly Express is a high-level interface for creating visualizations
import psutil # psutil is a library for retrieving information on running processes and system utilization (CPU, memory, disks, network, sensors) in Python
import pandas as pd # Pandas is a powerful data manipulation library
from datetime import datetime # This module provides classes for manipulating dates and times

# Store data over time
data = pd.DataFrame(columns=["time", "fps", "cpu_usage", "gpu_usage", "memory_usage"]) # This creates an empty DataFrame with specified columns to store performance data
# Function to simulate data collection (replace with actual data collection in a real application)

app = dash.Dash(__name__) # Initialize the Dash app
# Define the layout of the dashboard
metric_dropdown =dcc.Dropdown(
    id='metric-dropdown', # This is the ID of the dropdown component, which will be used in the callback to identify it
    options=[ # This defines the options that will appear in the dropdown menu
        {'label': 'Frames Per Second (FPS)', 'value': 'fps'}, # Option for FPS
        {'label': 'CPU Usage (%)', 'value': 'cpu_usage'}, # Option for CPU usage
        {'label': 'GPU Usage (%)', 'value': 'gpu_usage'}, # Option for GPU usage
        {'label': 'Memory Usage (GB)', 'value': 'memory_usage'} # Option for memory usage
    ],
    value='cpu_usage' # This sets the default value of the dropdown to CPU usage
)

performance_graph = dcc.Graph(id='performance-graph') # This creates a Graph component that will display the performance data, with an ID for referencing in the callback

app.layout = html.Div([ # This defines the layout of the dashboard, which is a Div containing several components
    html.H2("Game Performance Dashboard"), # This adds a header to the dashboard
    metric_dropdown, # This adds the metric dropdown to the layout
    performance_graph,# This adds the performance graph to the layout
    dcc.Interval(
        id='interval-component', # This is the ID of the interval component, which will be used in the callback to identify it
        interval=1000, # This sets the interval to 1000 milliseconds (1 second), meaning the callback will be triggered every second
        n_intervals=0 # This initializes the number of intervals to 0, which will increment each time the interval triggers
    )
])

@app.callback(
    Output('performance-graph', 'figure'), # This specifies that the output of the callback will be the figure property of the performance graph
    Input('metric-dropdown', 'value'), # This specifies that the input of the callback will be the value property of the metric dropdown
    Input('interval-component', 'n_intervals') # This specifies that the input of the callback will also be the n_intervals property of an interval component (not shown in the layout, but can be added to trigger updates at regular intervals)
)
def update_graph(selected_metric, n): # This function will be called whenever the selected metric change
    global data # Declare that we are using the global data variable

    new_data = {
        "time": datetime.now(), # Get the current time
        "fps": 60, # Simulate FPS (replace with actual FPS data)
        "cpu_usage": psutil.cpu_percent(), # Get CPU usage percentage
        "gpu_usage": 50, # Simulate GPU usage (replace with actual GPU usage data)
        "memory_usage": psutil.virtual_memory().used / (1024 ** 3) # Get memory usage in GB
    } # This creates a dictionary to store the new performance data

    data = pd.concat([data, pd.DataFrame([new_data])], ignore_index=True) # Append the new data to the existing DataFrame
    data = data.tail(50) # Keep only the last 50 entries in the DataFrame to limit the amount of data displayed

    fig = px.line(data, x='time', y=selected_metric, title=f'{selected_metric} Over Time') # This creates a line graph using Plotly Express, with time on the x-axis and the selected metric on the y-axis
    return fig # This returns the figure to be displayed in the performance graph
# Run the Dash app
if __name__ == '__main__':
    app.run(debug=True) # This starts the Dash server and allows you to view the dashboard in your web browser. The debug=True argument enables debug mode, which provides helpful error messages and automatically reloads the app when changes are made to the code.
    