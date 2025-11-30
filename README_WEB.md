# Image Measurement Tool - Web Version

A web-based application for measuring distances in images using Flask and HTML5 Canvas.

## Features

- **Modern Web Interface**: Beautiful, responsive design that works on any device
- **Load Images**: Drag and drop or click to upload images
- **Calibration**: Click 2 points on a known distance to calibrate the mm/pixel ratio
- **Measurement**: After calibration, measure any distance in the image in millimeters
- **Visual Feedback**: Points and lines are drawn on the canvas for clear visualization
- **Session Support**: Calibration data persists during your session

## Installation

1. Make sure you have Python 3.6+ installed
2. Install the required dependencies:

```bash
pip install -r requirements.txt
```

## Usage

1. Start the Flask server:

```bash
python web_measure.py
```

2. Open your web browser and navigate to:

```
http://localhost:5000
```

3. **Load an Image**: Click the "📁 Load Image" button and select an image file

4. **Calibrate**:
   - Click the "🎯 Calibrate" button
   - Click on 2 points in the image that represent a known distance
   - A modal will appear - enter the actual distance in millimeters
   - Click "OK" to complete calibration

5. **Measure**:
   - Click the "📐 Measure" button
   - Click on 2 points in the image
   - The distance will be displayed in the info panel

6. **Clear Points**: Click "🗑️ Clear Points" to remove the current points and start over

## File Structure

```
measure-object/
├── web_measure.py          # Flask backend application
├── templates/
│   └── index.html         # Frontend HTML/CSS/JavaScript
├── uploads/               # Uploaded images (auto-created)
├── requirements.txt       # Python dependencies
└── README_WEB.md         # This file
```

## Requirements

- Python 3.6+
- Flask for the web server
- Pillow (PIL) for image processing

## Features Comparison with Desktop Version

### Web Version Advantages:
- ✅ No installation required for end users
- ✅ Works on any device with a browser
- ✅ Modern, responsive UI
- ✅ Can be deployed to a server for remote access
- ✅ Beautiful gradient design

### Desktop Version Advantages:
- ✅ No need for a web server
- ✅ Works offline without network
- ✅ Direct file system access
- ✅ Simpler deployment

## Security Notes

- The current implementation uses a development server
- For production deployment, use a production WSGI server like Gunicorn
- Consider adding authentication for multi-user environments
- Uploaded images are stored temporarily in the uploads folder

## Production Deployment

For production deployment, use Gunicorn:

```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 web_measure:app
```

Or use any other WSGI server of your choice.

## Browser Compatibility

Works with all modern browsers:
- Chrome/Edge (recommended)
- Firefox
- Safari
- Opera

## Authors

J. Barthelemy

