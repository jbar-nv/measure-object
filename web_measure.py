from flask import Flask, render_template, request, jsonify, session
import os
import math
import base64
import uuid
from PIL import Image
import io
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = os.urandom(24)
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create uploads folder if it doesn't exist
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif', 'bmp', 'tiff'}


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


def calculate_distance(point1, point2):
    """Calculate Euclidean distance between two points"""
    return math.sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/upload', methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return jsonify({'error': 'No image file'}), 400
    
    file = request.files['image']
    
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400
    
    if file and allowed_file(file.filename):
        try:
            # Generate or retrieve session ID
            if 'session_id' not in session:
                session['session_id'] = str(uuid.uuid4())
            
            # Read and validate image
            image_data = file.read()
            image = Image.open(io.BytesIO(image_data))
            
            # Save to session
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], f"{session['session_id']}_{filename}")
            
            with open(filepath, 'wb') as f:
                f.write(image_data)
            
            # Store info in session
            session['image_path'] = filepath
            session['image_width'] = image.width
            session['image_height'] = image.height
            session['mm_per_pixel'] = None
            
            # Convert image to base64 for sending to client
            buffered = io.BytesIO(image_data)
            img_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')
            
            return jsonify({
                'success': True,
                'image': f"data:image/{image.format.lower()};base64,{img_base64}",
                'width': image.width,
                'height': image.height
            })
            
        except Exception as e:
            return jsonify({'error': f'Failed to process image: {str(e)}'}), 400
    
    return jsonify({'error': 'Invalid file type'}), 400


@app.route('/calibrate', methods=['POST'])
def calibrate():
    data = request.json
    
    if 'points' not in data or 'mm_distance' not in data:
        return jsonify({'error': 'Missing required data'}), 400
    
    points = data['points']
    mm_distance = float(data['mm_distance'])
    
    if len(points) != 2:
        return jsonify({'error': 'Need exactly 2 points'}), 400
    
    if mm_distance <= 0:
        return jsonify({'error': 'Distance must be positive'}), 400
    
    # Calculate pixel distance
    pixel_distance = calculate_distance(points[0], points[1])
    
    if pixel_distance == 0:
        return jsonify({'error': 'Points are the same'}), 400
    
    # Calculate mm per pixel
    mm_per_pixel = mm_distance / pixel_distance
    
    # Store in session
    session['mm_per_pixel'] = mm_per_pixel
    
    return jsonify({
        'success': True,
        'pixel_distance': pixel_distance,
        'mm_distance': mm_distance,
        'mm_per_pixel': mm_per_pixel
    })


@app.route('/measure', methods=['POST'])
def measure():
    data = request.json
    
    if 'points' not in data:
        return jsonify({'error': 'Missing points data'}), 400
    
    points = data['points']
    
    if len(points) != 2:
        return jsonify({'error': 'Need exactly 2 points'}), 400
    
    # Check if calibrated
    mm_per_pixel = session.get('mm_per_pixel')
    if mm_per_pixel is None:
        return jsonify({'error': 'Not calibrated. Please calibrate first.'}), 400
    
    # Calculate distance
    pixel_distance = calculate_distance(points[0], points[1])
    mm_distance = pixel_distance * mm_per_pixel
    
    return jsonify({
        'success': True,
        'pixel_distance': pixel_distance,
        'mm_distance': mm_distance
    })


@app.route('/get_calibration', methods=['GET'])
def get_calibration():
    mm_per_pixel = session.get('mm_per_pixel')
    return jsonify({
        'calibrated': mm_per_pixel is not None,
        'mm_per_pixel': mm_per_pixel
    })


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

