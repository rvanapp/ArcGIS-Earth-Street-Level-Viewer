"""
===============================================================================
                         ARCGIS EARTH STREET LEVEL VIEWER
===============================================================================

A lightweight utility that integrates street-level imagery access into
ArcGIS Earth. Select a location in ArcGIS Earth and quickly open street-level
imagery at the coordinates of your click.

Author:         Ryan Van Appledorn
Version:        1.0.0
Created:        December 2026
License:        MIT License
Platform:       Windows
Requires:       ArcGIS Earth 3.0.0 or newer

Copyright (c) 2026 Ryan Van Appledorn
===============================================================================
"""
from http.server import HTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs
from pathlib import Path
import sys
import subprocess
import threading
import time

LOG_FILE = Path.home() / "StreetLevelViewer_Log.txt"

def log(message):
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(message + "\n")


if getattr(sys, "frozen", False):
    BASE_DIR = Path(sys._MEIPASS)
else:
    BASE_DIR = Path(__file__).resolve().parent

KML_FILE = BASE_DIR / "street_level_viewer.kml"


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):
        params = parse_qs(urlparse(self.path).query)

        lon = float(params.get("lon", ["-86.2284"])[0])
        lat = float(params.get("lat", ["43.0631"])[0])
        elv = float(params.get("elv", ["100"])[0])

        kml = KML_FILE.read_text(encoding="utf-8")

        kml = kml.replace(
            "$COORDINATES",
            f"{lon},{lat},0"
        )

        kml = kml.replace("$LONGITUDE", f"{lon:.6f}")
        kml = kml.replace("$LATITUDE", f"{lat:.6f}")
        kml = kml.replace("$ELEVATION", f"{elv:.2f}")

        # Google Street View
        google_streetview_url = (
            "https://www.google.com/maps/@?api=1"
            "&map_action=pano"
            f"&viewpoint={lat},{lon}"
        )

        kml = kml.replace("$GOOGLESV", google_streetview_url)

        # Apple Maps Look Around
        #apple_look_around_url = (
        #    "https://maps.apple.com/look-around?coordinate="
        #    f"{lat},{lon}"
        #)

        #kml = kml.replace("APPLESV", apple_look_around_url)

        # Mapillary
        #mapillary_streetvew_url = (
        #    "https://www.mapillary.com/app/?pKey=1371524146715263&focus=photo"
        #    f"&lat={lat}&lng={lon}&z=17"
        #)

        #kml = kml.replace(
        #    "$MAPILLARY",
        #    mapillary_streetvew_url
        #)

        data = kml.encode("utf-8")

        print(f"Generated link for: {lat}, {lon}")

        self.send_response(200)
        self.send_header("Content-Type", "text/xml")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

ARCGIS_EARTH = Path(
    r"C:\Program Files\ArcGIS\ArcGIS Earth\bin\ArcGISEarth.exe"
)

# Start HTTP server
server = HTTPServer(("127.0.0.1", 8585), Handler)

server_thread = threading.Thread(
    target=server.serve_forever,
    daemon=True
)

server_thread.start()

print("Street-Level Viewer server started.")

try:
    if not ARCGIS_EARTH.exists():
        raise FileNotFoundError("ArcGIS Earth was not found.")

    subprocess.Popen(
        [str(ARCGIS_EARTH)],
        cwd=str(ARCGIS_EARTH.parent)
    )

    print("ArcGIS Earth launch requested.")

    def arcgis_is_running():
        result = subprocess.run(
            ["tasklist", "/FI", "IMAGENAME eq ArcGISEarth.exe", "/NH"],
            capture_output=True,
            text=True,
            creationflags=subprocess.CREATE_NO_WINDOW
        )

        return "ArcGISEarth.exe" in result.stdout

    for _ in range(60):
        if arcgis_is_running():
            break
        time.sleep(1)
    else:
        raise RuntimeError("ArcGIS Earth did not start.")

    print("ArcGIS Earth detected. Monitoring...")

    while arcgis_is_running():
        time.sleep(2)

    print("ArcGIS Earth closed.")

finally:
    print("Stopping Street-Level Viewer server...")

    server.shutdown()
    server.server_close()

    print("Street-Level Viewer server stopped.")
