# Image Measurement Tool

A Python application for measuring distances in images. Available in two versions:

1. **Desktop Version** (`image_measure.py`) - Tkinter GUI application
2. **Web Version** (`web_measure.py`) - Flask web application with modern UI

## Features

- **Load Images**: Support for common image formats (JPG, PNG, BMP, GIF, TIFF)
- **Calibration**: Click 2 points on a known distance to calibrate the mm/pixel ratio
- **Measurement**: After calibration, measure any distance in the image in millimeters
- **Visual Feedback**: Points and lines are drawn on the image for clear visualization

## Installation

1. Make sure you have Python 3.6+ installed
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

### Desktop Version

1. Run the desktop application:

```bash
python image_measure.py
```

### Web Version

1. Start the web server:

```bash
python web_measure.py
```

2. Open your browser and go to `http://localhost:5000`

For more details on the web version, see [README_WEB.md](README_WEB.md)

2. **Load an Image**: Click the "Load Image" button and select an image file

3. **Calibrate**:
   - Click the "Calibrate" button
   - Click on 2 points in the image that represent a known distance
   - Enter the actual distance in millimeters when prompted
   - The application will calculate the mm/pixel ratio

4. **Measure**:
   - Click the "Measure" button
   - Click on 2 points in the image
   - The application will display the distance in millimeters

5. **Clear Points**: Click "Clear Points" to remove the current points and start over

## Requirements

### Desktop Version
- Python 3.6+
- Pillow (PIL) for image handling
- tkinter (usually comes with Python)

### Web Version
- Python 3.6+
- Flask for web server
- Pillow (PIL) for image processing

Both versions are installed via:
```bash
pip install -r requirements.txt
```

## How It Works

1. **Calibration Phase**: You provide a reference by clicking two points on an object of known length. The software calculates the mm/pixel ratio.

2. **Measurement Phase**: Using the calibrated ratio, you can measure any distance in the image by clicking two points.

3. **Coordinate System**: All measurements are done in the original image coordinates, ensuring accuracy regardless of display scaling.

## Author

J. Barthelemy