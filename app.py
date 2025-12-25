from flask import Flask, render_template, request
import requests

app = Flask(__name__)

# For geocoding
nominatim_url = 'http://localhost'

# For routing
graphhopper_url = 'http://localhost:8989'


@app.route('/')
def index():
    return render_template('index.html')

@app.route('/search')
def search():
    # Get the search term
    q = request.args.get('q', 'test')

    # Make request
    r = requests.get(f'{nominatim_url}/search?q={q}')

    json_data = r.json()

    return json_data

@app.route('/route')
def route():
    source_input = request.args.get('source', 'test')
    destination_input = request.args.get('destination', 'test')

    source = requests.get(f'{nominatim_url}/search?q={source_input}')    
    destination = requests.get(f'{nominatim_url}/search?q={destination_input}')

    source = source.json()[0]
    destination = destination.json()[0]

    data = {
        'points': [
            [source["lon"], source["lat"]],
            [destination["lon"], destination["lat"]]
        ],
        'profile': "car"
    }
    print(data)

    r = requests.post(f'{graphhopper_url}/route', json=data)

    json_data = r.json()

    return json_data
