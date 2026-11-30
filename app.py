# Optional API example: pip install flask pyswisseph
from flask import Flask, jsonify, request
from datetime import datetime
import swisseph as swe

app = Flask(__name__)
swe.set_sid_mode(swe.SIDM_LAHIRI)

@app.get("/api/panchang")
def panchang():
    date_text = request.args.get("date", datetime.now().strftime("%Y-%m-%d"))
    latitude = float(request.args.get("lat", "28.6139"))
    longitude = float(request.args.get("lon", "77.2090"))
    date = datetime.strptime(date_text, "%Y-%m-%d")
    # 12:00 IST = 06:30 UTC. This sample returns longitudes at that instant.
    jd = swe.julday(date.year, date.month, date.day, 6.5)
    flags = swe.FLG_SWIEPH | swe.FLG_SIDEREAL | swe.FLG_SPEED
    sun = swe.calc_ut(jd, swe.SUN, flags)[0][0]
    moon = swe.calc_ut(jd, swe.MOON, flags)[0][0]
    elongation = (moon - sun) % 360
    return jsonify({
        "date": date_text, "latitude": latitude, "longitude": longitude,
        "sun_sidereal_longitude": sun, "moon_sidereal_longitude": moon,
        "tithi_number_at_noon": int(elongation // 12) + 1,
        "nakshatra_number_at_noon": int(moon // (360 / 27)) + 1,
        "yoga_number_at_noon": int(((sun + moon) % 360) // (360 / 27)) + 1,
        "note": "Starter example; add local rise/set and event-time solving for production."
    })

if __name__ == "__main__":
    app.run(debug=True)  # Set debug=False in production
