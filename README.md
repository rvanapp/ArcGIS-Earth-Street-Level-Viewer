# ArcGIS Earth Street-Level Viewer

A lightweight utility that integrates street-level imagery access into ArcGIS Earth. Select a location in ArcGIS Earth and quickly open street-level imagery at the coordinates of your click.

## First-Time Setup

Complete the following steps before using the utility for the first time.

1. Install **ArcGIS Earth 3.0.0 or newer**.
2. Open ArcGIS Earth (not the `ArcGIS Earth Street View.exe` included with this utility).
3. Click **Settings**.
4. Select **Advanced**.
5. Under **Manage Configuration File**, add the `street_level_viewer_config.xml` file included with this utility.
6. Locate the newly added configuration file.
7. Click the three-dot menu next to the configuration file.
8. Set `street_level_viewer_config.xml` as the **Active** configuration.
9. Close ArcGIS Earth.

The initial configuration only needs to be completed once.

## How to Use

1. Double-click `ArcGIS Earth Street Level Viewer.exe` to launch the utility.
2. ArcGIS Earth will open automatically.
3. Navigate to the area you want to explore.
4. Hold **Ctrl** and right-click on a road or location.
5. A popup will appear with a link to street-level imagery at the coordinates of your click.
6. Click the link to open street-level imagery in your default web browser.

## Disclaimer

Street-level imagery is not available everywhere. Not all locations selected in ArcGIS Earth will have available imagery.

This utility does not indicate or identify locations where street-level imagery is currently available. Imagery availability depends on the coverage and services provided by the respective imagery providers.

This is an independent utility and is not affiliated with or endorsed by Esri or any third-party imagery provider.

## Screenshots

### Adding Config File
![ArcGIS Earth Street-Level Viewer](screenshots/ArcGIS%20Earth%20Street%20Level%20Viewer%20Config.png)

### Ctrl + Right Click
Pulls up popup showing coordinates and elevation as well as link to ground level imagery.
![ArcGIS Earth Street-Level Viewer](screenshots/ArcGIS%20Earth%20Street%20Level%20Viewer%20Ctrl%20Right%20Click.png)

### Google Street View Imagery From Link
![ArcGIS Earth Street-Level Viewer](screenshots/ArcGIS%20Earth%20Street%20Level%20Viewer%20Google%20Street%20View.png)

## License

Copyright (c) 2026 Ryan Van Appledorn

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
