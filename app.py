from doctest import debug

import  numpy as np
import pandas as pd
import plotly.graph_objects as go
from dash import html, dcc, callback
import  dash
#import dash_html_components as html
from dash.dependencies import Input ,Output
import plotly.express as px


external_stylesheets = [
    "https://cdn.jsdelivr.net/npm/bootstrap@4.5.3/dist/css/bootstrap.min.css"
]

patients = pd.read_csv('state_wise_daily data file IHHPET.csv')

Total = patients.shape[0]
Active=patients[patients['Status']=='Confirmed'].shape[0]
Recovered=patients[patients['Status']=='Recovered'].shape[0]
Deaths=patients[patients['Status']=='Deceased'].shape[0]

options = [
    {'label':'All','value':'All'},
    {'label':'Hospitalized','value':'Hospitalized'},
    {'label':'Recovered','value':'Recovered'},
    {'label':'Deceased','value':'Deceased'},
    
]

options1 = [
    {'label':'All', 'value':'All'},
    {'label':'Mask', 'value':'Mask'},
    {'label':'Sanitizer', 'value':'Sanitizer'},
    {'label':'Oxygen', 'value':'Oxygen'},
]

options2 = [
    {'label':'All', 'value':'Status'},
    {'label':'Red Zone','value':'Red Zone'},
    {'label':'Blue Zone','value':'Blue Zone'},
    {'label':'Green Zone','value':'Green Zone'},
    {'label':'Orange Zone','value':'Orange Zone'},
]

app = dash.Dash(__name__, external_stylesheets=external_stylesheets)
app.layout = html.Div([
    html.H1('Corona Virus Pandemic',style={'color':'#000000', 'text-align':'center'}),

    html.Div([

        html.Div([

            html.Div([

                html.Div([

                    html.H3('Total Cases'),
                    html.H4(Total)

                ],className='card-body text-center')

            ],className='card bg-danger text-white text-center')

        ],className='col-md-3'),

        html.Div([

            html.Div([

                html.Div([

                    html.H3("Active Cases"),
                    html.H4(Active)

                ],className='card-body text-center')

            ],className='card bg-primary text-white text-center')

        ],className='col-md-3'),

        html.Div([

            html.Div([

                html.Div([

                    html.H3('Recovered Cases'),
                    html.H4(Recovered)

                ],className='card-body text-center')

            ],className='card bg-warning text-white text-center')

        ],className='col-md-3'),

        html.Div([

            html.Div([

                html.Div([

                    html.H3('Total Death '),
                    html.H4(Deaths)

                ],className='card-body text-center')

            ],className='card bg-success  text-white text-center')

        ],className='col-md-3')

    ],className='row'),


    html.Div([

        html.Div([

            html.Div([

                html.Div([

                    dcc.Dropdown(id='plot-graph',options=options1, value = 'All'),
                    dcc.Graph(id='graph')

                ],className='card-body', style={'background-color':'purple'})

            ],className='card')

            ],className='col-md-6'),

        html.Div([

            html.Div([

                html.Div([

                    dcc.Dropdown(id='my_dropdown', options=options2, value='Status', style={'width':'100%'}),
                    dcc.Graph(id='the_graph')

                ],className='card-body bg-info')

            ],className='card')
        ],className='col-md-6')

    ],className='row'),


    html.Div([
        html.Div([
            html.Div([
                html.Div([
                    dcc.Dropdown(id='picker', options=options, value='All'),
                    dcc.Graph(id='bar')
                ], className='card-body',style={'background-color':'aqua'})
            ], className='card')
        ],className='col-md-12')
    ],className='row')
],className='container')


@app.callback(Output('bar','figure'),[Input('picker','value')])

def update_graph(type):

    if type == 'All':
        return {'data':[go.Bar(x=patients['State'], y=patients['Total'])],
                'layout':go.Layout(title='State Total Count',plot_bgcolor='orange')
                }

    if type == 'Hospitalized':
        return {'data':[go.Bar(x=patients['State'], y=patients['Hospitalized'])],
                'layout':go.Layout(title='State Total Count',plot_bgcolor='orange')
                }

    if type == 'Recovered':
        return {'data':[go.Bar(x=patients['State'], y=patients['Recovered'])],
                'layout':go.Layout(title='State Total Count',plot_bgcolor='orange')
                }

    if type == 'Deceased':
        return {'data':[go.Bar(x=patients['State'], y=patients['Deceased'])],
                'layout':go.Layout(title='State Total Count',plot_bgcolor='orange')
                }

@app.callback(Output('graph','figure'),[Input('plot-graph','value')])

def generate_graph(type):

    if type == 'All':
        return {'data':[go.Line(x=patients['Status'],y=patients['Total'])],
                'layout':go.Layout(title='Commodities Total Count', plot_bgcolor='pink')}

    if type == 'Mask':
        return {'data': [go.Line(x=patients['Status'], y=patients['Mask'])],
                'layout': go.Layout(title='Commodities Total Count', plot_bgcolor='pink')}

    if type == 'Sanitizer':
        return {'data': [go.Line(x=patients['Status'], y=patients['Sanitizer'])],
                'layout': go.Layout(title='Commodities Total Count', plot_bgcolor='pink')}

    if type == 'Oxygen':
        return {'data': [go.Line(x=patients['Status'], y=patients['Oxygen'])],
                'layout': go.Layout(title='Commodities Total Count', plot_bgcolor='pink')}

@app.callback(Output('the_graph','figure'),[Input('my_dropdown','value')])

def generate_graph(my_dropdown):

    piechart = px.pie(data_frame=patients, names=my_dropdown , hole = 0.3)

    return  (piechart)

if __name__== '__main__':
    app.run(debug=True)
