import json

geojson = {
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "properties": {
        "id": "Mansar"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629307.163, 489750.218]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Pushkar"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629290.100, 489848.327]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Old acad block"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629499.116, 490188.155]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Fulgar"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629371.147, 489441.671]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Egret"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629290.100, 490226.545]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Dedhar"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629366.882, 490300.483]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Braeg"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629304.319, 490286.264]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Chinar"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629174.929, 489426.031]
      }
    },
    {
      "type": "Feature",
      "properties": {
        "id": "Medical unit"
      },
      "geometry": {
        "type": "Point",
        "coordinates": [3629237.491, 490353.092]
      }
    }
  ]
}

# Save to a GeoJSON file
with open("data.geojson", "w") as file:
    json.dump(geojson, file, indent=4)

print("GeoJSON file saved as 'data.geojson'")