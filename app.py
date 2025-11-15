import dash
from dash import html, dcc
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from dash.dependencies import Input, Output



external_stylesheet = [
    {
        'href':"https://cdn.jsdelivr.net/npm/bootstrap@5.0.2/dist/css/bootstrap.min.css",
        'rel':"stylesheet",
        'integrity':"sha384-EVSTQN3/azprG1Anm3QDgpJLIm9Nao0Yz1ztcQTwFspd3yD65VohhpuuCOmLASjC",
        'crossorigin':"anonymous"
    }
]

patients = pd.read_csv("state_wise_daily data file IHHPET.csv")
Active = patients[patients['Status'] == 'Confirmed'].shape[0]
Total = patients['Status'].shape[0]
Recovered = patients[patients['Status'] == 'Recovered'].shape[0]
Deceased = patients[patients['Status'] == 'Deceased'].shape[0]

options = [
    {'label':'All','value':'All'},
    {'label':'Hospitalized','value':'Hospitalized'},
    {'label':'Recovered','value':'Recovered'},
    {'label':'Deceased','value':'Deceased'}
]

options1 = [
    {'label':'All','value':'All'},
    {'label':'Mask','value':'Mask'},
    {'label':'Sanitizer','value':'Sanitizer'},
    {'label':'Oxygen','value':'Oxygen'}
]

options2 = [
    {'label':'All','value':'Status'},
    {'label':'Red Zone','value':'Red Zone'},
    {'label':'Blue Zone','value':'Blue Zone'},
    {'label':'Green Zone','value':'Green Zone'},
    {'label':'Orange Zone','value':'Orange Zone'}
]

app = dash.Dash(__name__,external_stylesheets=external_stylesheet)
app.layout = html.Div([
    html.Div([
        html.H1('Corona Virus Pandemic',style={'color':'#000000','textAlign':'center'})
    ],className = 'container'),
    html.Div([
        html.Div([
html.Div([
            html.Div([
                html.Div([
                    html.H3('Total Cases',className = 'text-light'),
                    html.H4(Total,className='text-light')
                ],className = 'card-body',style={'border': '4px solid #000000', 'border-radius': '10px', 'padding': '10px'})
            ],className='card bg-danger')
        ],className = 'col-md-3'),
        html.Div([html.Div([
                html.Div([
                    html.H3('Confirmed Cases',className = 'text-dark'),
                    html.H4(Active,className='text-dark')
                ],className = 'card-body',style={'border': '4px solid #000000', 'border-radius': '10px', 'padding': '10px'})
            ],className='card bg-info')
        ],className = 'col-md-3'),
        html.Div([html.Div([
                html.Div([
                    html.H3('Recovered Cases',className = 'text-dark'),
                    html.H4(Recovered,className='text-dark')
                ],className = 'card-body',style={'border': '4px solid #000000', 'border-radius': '10px', 'padding': '10px'})
            ],className='card bg-warning')
        ],className = 'col-md-3'),
        html.Div([html.Div([
                html.Div([
                    html.H3('Deceased Cases',className = 'text-light'),
                    html.H4(Deceased,className='text-light')
                ],className = 'card-body',style={'border': '4px solid #000000', 'border-radius': '10px', 'padding': '10px'})
            ],className='card bg-success')
        ],className = 'col-md-3')
        ],className = 'row')
    ],className = 'container',
        style={'margin-bottom': '20px'}),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.Div([
                        dcc.Dropdown(id = 'plot-graph',options = options1, value = 'All'),
                        dcc.Graph(id = 'graph1')
                    ],className = 'card-body',style={'border': '4px solid #28a745', 'border-radius': '10px', 'padding': '20px'})
                ],className = 'card')
            ],className = 'col-md-6'),
            html.Div([
                html.Div([
                    html.Div([
                        dcc.Dropdown(id = 'my_dropdown', options=options2, value='Status',style={"width": "100%"}),
                        dcc.Graph(id = 'graph2')
                    ],className = 'card-body',style={'border': '4px solid #28a745', 'border-radius': '10px', 'padding': '20px'})
                ],className = 'card')],className = 'col-md-6')
        ],className = 'row')
    ],className = 'container',
        style={'margin-bottom': '20px'}),
    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    html.Div([
                        dcc.Dropdown(id='picker',options = options, value = 'All'),
                        dcc.Graph(id='bar')
                    ],className = 'card-body',style={'border': '4px solid #dc3545', 'border-radius': '10px', 'padding': '20px'})
                ],className = 'card')
            ],className='col-md-12')
        ],className='row')
    ],className = 'container',
        style={'margin-bottom': '20px'}),
])

@app.callback(Output('bar','figure'),[Input('picker','value')])
def update_graph3(type):
    if type == 'All':
        return {'data': [go.Bar(x=patients['State'], y=patients['Total'])],
                'layout': go.Layout(title="State Total Count", plot_bgcolor='orange')}
    elif type == "Hospitalized":
        return {'data': [go.Bar(x=patients['State'], y=patients['Hospitalized'])],
                'layout': go.Layout(title="State Total Count", plot_bgcolor='orange')}
    elif type == "Recovered":
        return {'data': [go.Bar(x=patients['State'], y=patients['Recovered'])],
                'layout': go.Layout(title="State Total Count", plot_bgcolor='orange')}
    elif type == "Deceased":
        return {'data': [go.Bar(x=patients['State'], y=patients['Deceased'])],
                'layout': go.Layout(title="State Total Count", plot_bgcolor='orange')}

@app.callback(Output('graph1','figure'),
                     [Input('plot-graph','value')]
)
def update_graph1(type):
    if type == 'All':
        return {'data':[go.Scatter(x = patients['Status'],y = patients['Total'])],
                'layout':go.Layout(title='Commodities Total Count', plot_bgcolor = 'pink')}
    if type == 'Mask':
        return {'data':[go.Scatter(x = patients['Mask'],y = patients['Total'])],
                'layout':go.Layout(title='Commodities Total Count', plot_bgcolor = 'pink')}
    if type == 'Sanitizer':
        return {'data':[go.Scatter(x = patients['Sanitizer'],y = patients['Total'])],
                'layout':go.Layout(title='Commodities Total Count', plot_bgcolor = 'pink')}
    if type == 'Oxygen':
        return {'data':[go.Scatter(x = patients['Oxygen'],y = patients['Total'])],
                'layout':go.Layout(title='Commodities Total Count', plot_bgcolor = 'pink')}

@app.callback(Output('graph2','figure'),
              [Input('my_dropdown','value')])
def update_graph2(my_dropdown):
    piechart = px.pie(data_frame=patients.head(10), names=my_dropdown, hole=0.51)
    return (piechart)

if __name__ == '__main__':
    app.run(debug = True)