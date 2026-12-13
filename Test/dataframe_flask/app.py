from flask import Flask, render_template
import pandas as pd

app = Flask(__name__)

# Beispiel DataFrame
data = {
    'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'George', 'George', 'Frank', 'Eva', 'David', 'Charlie', 'Bob', 'Alice', 'Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'George', 'George', 'Frank', 'Eva', 'David', 'Charlie', 'Bob', 'Alice', 'Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'George', 'George', 'Frank', 'Eva', 'David', 'Charlie', 'Bob', 'Alice', 'Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'George', 'George', 'Frank', 'Eva', 'David', 'Charlie', 'Bob', 'Alice', 'Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank', 'George', 'George', 'Frank', 'Eva', 'David', 'Charlie', 'Bob', 'Alice'],
    'Alter': [24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75, 24, 30, 22, 35, 28, 55, 75],
    'Stadt': ['Berlin', 'München', 'Hamburg', 'Köln', 'Frankfurt', 'Düsseldorf', 'Stuttgart', 'Stuttgart', 'Düsseldorf', 'Frankfurt','Köln', 'Hamburg', 'München', 'Berlin', 'Berlin', 'München', 'Hamburg', 'Köln', 'Frankfurt', 'Düsseldorf', 'Stuttgart', 'Stuttgart', 'Düsseldorf', 'Frankfurt','Köln', 'Hamburg', 'München', 'Berlin', 'Berlin', 'München', 'Hamburg', 'Köln', 'Frankfurt', 'Düsseldorf', 'Stuttgart', 'Stuttgart', 'Düsseldorf', 'Frankfurt','Köln', 'Hamburg', 'München', 'Berlin', 'Berlin', 'München', 'Hamburg', 'Köln', 'Frankfurt', 'Düsseldorf', 'Stuttgart', 'Stuttgart', 'Düsseldorf', 'Frankfurt','Köln', 'Hamburg', 'München', 'Berlin', 'Berlin', 'München', 'Hamburg', 'Köln', 'Frankfurt', 'Düsseldorf', 'Stuttgart', 'Stuttgart', 'Düsseldorf', 'Frankfurt','Köln', 'Hamburg', 'München', 'Berlin']
}
df = pd.DataFrame(data)

@app.route('/')
def index():
    return render_template('index.html', tables=[df.to_html(classes='data', index=False, escape=False)], titles=df.columns.values)

if __name__ == '__main__':
    app.run(debug=True)





