# Simple Dash app that reads shipments_state parquet and displays a table + map.
import dash
from dash import html, dcc, dash_table
import pandas as pd
import os

app = dash.Dash(__name__)
state_path = os.path.join(os.path.dirname(__file__), "..", "warehouse", "shipments_state")
df = pd.DataFrame()
# Try to load if exists (parquet or csv)
try:
    import glob, pyarrow.parquet as pq
    import pyarrow as pa
    # attempt to read parquet files if present
    import os, pathlib
    p = pathlib.Path(state_path)
    if p.exists():
        # read all parquet files in folder
        files = list(p.glob('*.parquet'))
        if files:
            df = pd.concat([pd.read_parquet(str(f)) for f in files], ignore_index=True)
except Exception as e:
    # fallback to csv
    csvp = os.path.join(os.path.dirname(__file__), "..", "data_outputs", "shipments.csv")
    if os.path.exists(csvp):
        df = pd.read_csv(csvp)

app.layout = html.Div([
    html.H3('LCT — Shipments State (sample)'),
    html.Div([html.Div(f'Total rows: {len(df)}')]),
    dash_table.DataTable(df.head(200).to_dict('records'), [{"name":c,"id":c} for c in df.columns], page_size=10)
])

if __name__ == '__main__':
    app.run(debug=True, port=8050)
