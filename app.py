
from flask import Flask, render_template, jsonify

app = Flask(__name__)

buildings = [
    {"name": "College Block A", "usage": 1200, "normal": 1000},
    {"name": "College Block B", "usage": 950, "normal": 1000},
    {"name": "Girls Hostel", "usage": 2400, "normal": 1200},
    {"name": "Boys Hostel", "usage": 1100, "normal": 1000},
    {"name": "Library", "usage": 700, "normal": 800}
]

def detect_anomaly(usage, normal):
    return usage > normal * 1.5

@app.route("/")
def home():
    total_usage = sum(b["usage"] for b in buildings)

    alerts = sum(
        1 for b in buildings
        if detect_anomaly(b["usage"], b["normal"])
    )

    for building in buildings:
        building["status"] = (
            "Possible Leak"
            if detect_anomaly(
                building["usage"],
                building["normal"]
            )
            else "Normal"
        )

    return render_template(
        "index.html",
        buildings=buildings,
        total_usage=total_usage,
        alerts=alerts,
        building_count=len(buildings)
    )

@app.route("/api/data")
def api_data():
    return jsonify({
        "buildings": buildings,
        "total_usage": sum(b["usage"] for b in buildings),
        "alerts": sum(
            1 for b in buildings
            if detect_anomaly(b["usage"], b["normal"])
        )
    })

if __name__ == "__main__":
    app.run(debug=True)
