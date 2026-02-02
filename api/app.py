from flask import Flask, render_template
import plotly.graph_objects as go
import plotly.io as pio
import random

app = Flask(__name__, template_folder='../templates')

def generate_pie_chart():
    labels = ['Engineering', 'Marketing', 'Sales', 'Support']
    values = [random.randint(10, 100) for _ in range(4)]
    fig = go.Figure(data=[go.Pie(labels=labels, values=values, hole=.3)])
    fig.update_layout(title_text="Live Department Resource Allocation")
    return pio.to_json(fig)

@app.route('/')
def index():
    chart_json = generate_pie_chart()
    return render_template('index.html', chart_json=chart_json)

# ADD THESE LINES BELOW:
if __name__ == "__main__":
    app.run(debug=True)