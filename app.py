from flask import Flask, jsonify, render_template, request
import requests

from utils import get_hanoi_bbox, find_center_of_bbox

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
    source_lon = request.args.get('sourceLon')
    source_lat = request.args.get('sourceLat')
    destination_lon = request.args.get('destinationLon')
    destination_lat = request.args.get('destinationLat')

    data = {
        'points': [
            [source_lon, source_lat],
            [destination_lon, destination_lat]
        ],
        'profile': "motorcycle",
    }

    r = requests.post(f'{graphhopper_url}/route', json=data)

    json_data = r.json()

    return json_data

@app.route('/map')
def display_map():
    return render_template('map.html')

@app.route('/api/map-config')
def get_map_config():
    hanoi_bounds = get_hanoi_bbox()
    center = find_center_of_bbox(hanoi_bounds)

    return jsonify(
        {
            'center': center,
            'hanoi_bounds': hanoi_bounds
        }
    )

