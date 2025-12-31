export function decodePath(encoded, is3D) {
    // var start = new Date().getTime();
    var len = encoded.length;
    var index = 0;
    var array = [];
    var lat = 0;
    var lng = 0;
    var ele = 0;

    while (index < len) {
        var b;
        var shift = 0;
        var result = 0;
        do {
            b = encoded.charCodeAt(index++) - 63;
            result |= (b & 0x1f) << shift;
            shift += 5;
        } while (b >= 0x20);
        var deltaLat = ((result & 1) ? ~(result >> 1) : (result >> 1));
        lat += deltaLat;

        shift = 0;
        result = 0;
        do {
            b = encoded.charCodeAt(index++) - 63;
            result |= (b & 0x1f) << shift;
            shift += 5;
        } while (b >= 0x20);
        var deltaLon = ((result & 1) ? ~(result >> 1) : (result >> 1));
        lng += deltaLon;

        if (is3D) {
            // elevation
            shift = 0;
            result = 0;
            do
            {
                b = encoded.charCodeAt(index++) - 63;
                result |= (b & 0x1f) << shift;
                shift += 5;
            } while (b >= 0x20);
            var deltaEle = ((result & 1) ? ~(result >> 1) : (result >> 1));
            ele += deltaEle;
            array.push([lng * 1e-5, lat * 1e-5, ele / 100]);
        } else
            array.push([lng * 1e-5, lat * 1e-5]);
    }
    // var end = new Date().getTime();
    // console.log("decoded " + len + " coordinates in " + ((end - start) / 1000) + "s");
    return array;
}

export async function handleSearchLocation(map, marker, searchResultDiv, input, dataObj) {
    // Clear searchResult
    searchResultDiv.innerHTML = '';
    
    // Search for the location
    let response = await fetch(`/search?q=${input.value}`);
    let locations = await response.json();

    for (const location of locations) {
        const locationContainer = document.createElement('div');
        locationContainer.className = 'location-container';
        locationContainer.innerHTML = `
            <div class="big-text">${location.name}</div>
            <div class="small-text">${location.type}</div>
            <div class="medium-text">${location.display_name}</div>
        `

        // When the location is choosen
        locationContainer.addEventListener('click', (event) => {
            input.value = location.name;
            searchResultDiv.innerHTML = '';

            // Fill the data
            dataObj['lon'] = location.lon;
            dataObj['lat'] = location.lat;

            map.flyTo({
                center: [
                    location.lon,
                    location.lat
                ],
                essential: true
            })

            // Move the marker
            marker.setLngLat([location.lon, location.lat]).addTo(map);
        });

        searchResultDiv.appendChild(locationContainer);
    }
}

