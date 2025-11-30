import tkinter as tk
from tkinter import filedialog, messagebox, simpledialog
from PIL import Image, ImageTk, ImageDraw
import math


class ImageMeasurementApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Measurement Tool")
        
        # State variables
        self.image = None
        self.photo_image = None
        self.original_image = None
        self.display_image = None
        self.canvas_image_id = None
        
        self.mm_per_pixel = None
        self.mode = None  # 'calibrate' or 'measure'
        self.points = []
        
        # Create UI
        self.create_ui()
        
    def create_ui(self):
        # Control frame
        control_frame = tk.Frame(self.root)
        control_frame.pack(side=tk.TOP, fill=tk.X, padx=5, pady=5)
        
        # Buttons
        self.load_btn = tk.Button(control_frame, text="Load Image", command=self.load_image)
        self.load_btn.pack(side=tk.LEFT, padx=5)
        
        self.calibrate_btn = tk.Button(control_frame, text="Calibrate", command=self.start_calibration, state=tk.DISABLED)
        self.calibrate_btn.pack(side=tk.LEFT, padx=5)
        
        self.measure_btn = tk.Button(control_frame, text="Measure", command=self.start_measurement, state=tk.DISABLED)
        self.measure_btn.pack(side=tk.LEFT, padx=5)
        
        self.clear_btn = tk.Button(control_frame, text="Clear Points", command=self.clear_points)
        self.clear_btn.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_label = tk.Label(control_frame, text="Load an image to begin", fg="blue")
        self.status_label.pack(side=tk.LEFT, padx=20)
        
        # Canvas for image display
        self.canvas = tk.Canvas(self.root, bg="gray", width=800, height=600)
        self.canvas.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)
        self.canvas.bind("<Button-1>", self.on_canvas_click)
        
    def load_image(self):
        file_path = filedialog.askopenfilename(
            title="Select an image",
            filetypes=[
                ("Image files", "*.jpg *.jpeg *.png *.bmp *.gif *.tiff"),
                ("All files", "*.*")
            ]
        )
        
        if not file_path:
            return
            
        try:
            self.original_image = Image.open(file_path)
            self.display_image = self.original_image.copy()
            self.update_canvas()
            
            self.calibrate_btn.config(state=tk.NORMAL)
            self.status_label.config(text="Image loaded. Click 'Calibrate' to start calibration.")
            self.points = []
            self.mode = None
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load image: {str(e)}")
    
    def update_canvas(self):
        if self.display_image is None:
            return
            
        # Resize image to fit canvas while maintaining aspect ratio
        canvas_width = self.canvas.winfo_width()
        canvas_height = self.canvas.winfo_height()
        
        if canvas_width <= 1 or canvas_height <= 1:
            canvas_width = 800
            canvas_height = 600
        
        img_width, img_height = self.display_image.size
        
        # Calculate scaling factor
        scale_w = canvas_width / img_width
        scale_h = canvas_height / img_height
        scale = min(scale_w, scale_h, 1.0)  # Don't scale up
        
        new_width = int(img_width * scale)
        new_height = int(img_height * scale)
        
        resized_image = self.display_image.resize((new_width, new_height), Image.LANCZOS)
        self.photo_image = ImageTk.PhotoImage(resized_image)
        
        # Center image on canvas
        x_offset = (canvas_width - new_width) // 2
        y_offset = (canvas_height - new_height) // 2
        
        if self.canvas_image_id:
            self.canvas.delete(self.canvas_image_id)
        
        self.canvas_image_id = self.canvas.create_image(
            x_offset, y_offset, anchor=tk.NW, image=self.photo_image
        )
        
        # Store scale and offset for coordinate conversion
        self.scale = scale
        self.x_offset = x_offset
        self.y_offset = y_offset
        
    def canvas_to_image_coords(self, canvas_x, canvas_y):
        """Convert canvas coordinates to original image coordinates"""
        img_x = (canvas_x - self.x_offset) / self.scale
        img_y = (canvas_y - self.y_offset) / self.scale
        return img_x, img_y
    
    def start_calibration(self):
        self.mode = 'calibrate'
        self.points = []
        self.display_image = self.original_image.copy()
        self.update_canvas()
        self.status_label.config(text="Calibration: Click on 2 points to create a reference line.")
        
    def start_measurement(self):
        self.mode = 'measure'
        self.points = []
        self.display_image = self.original_image.copy()
        self.update_canvas()
        self.status_label.config(text="Measurement: Click on 2 points to measure distance.")
        
    def clear_points(self):
        self.points = []
        if self.original_image:
            self.display_image = self.original_image.copy()
            self.update_canvas()
        if self.mode == 'calibrate':
            self.status_label.config(text="Calibration: Click on 2 points to create a reference line.")
        elif self.mode == 'measure':
            self.status_label.config(text="Measurement: Click on 2 points to measure distance.")
    
    def on_canvas_click(self, event):
        if self.mode is None or self.original_image is None:
            return
        
        # Convert canvas coordinates to image coordinates
        img_x, img_y = self.canvas_to_image_coords(event.x, event.y)
        
        # Check if click is within image bounds
        img_width, img_height = self.original_image.size
        if img_x < 0 or img_x >= img_width or img_y < 0 or img_y >= img_height:
            return
        
        self.points.append((img_x, img_y))
        
        # Draw point on image
        self.draw_points()
        
        if len(self.points) == 2:
            if self.mode == 'calibrate':
                self.complete_calibration()
            elif self.mode == 'measure':
                self.complete_measurement()
    
    def draw_points(self):
        """Draw points and lines on the display image"""
        self.display_image = self.original_image.copy()
        draw = ImageDraw.Draw(self.display_image)
        
        # Draw points
        point_radius = max(3, int(5 / self.scale)) if hasattr(self, 'scale') else 5
        for point in self.points:
            x, y = point
            draw.ellipse(
                [x - point_radius, y - point_radius, x + point_radius, y + point_radius],
                fill='red', outline='red'
            )
        
        # Draw line if we have 2 points
        if len(self.points) == 2:
            draw.line(self.points, fill='red', width=max(2, int(3 / self.scale)) if hasattr(self, 'scale') else 3)
        
        self.update_canvas()
    
    def calculate_distance(self, point1, point2):
        """Calculate Euclidean distance between two points"""
        return math.sqrt((point2[0] - point1[0])**2 + (point2[1] - point1[1])**2)
    
    def complete_calibration(self):
        pixel_distance = self.calculate_distance(self.points[0], self.points[1])
        
        # Ask user for the real-world distance
        mm_distance = simpledialog.askfloat(
            "Calibration",
            f"Distance in pixels: {pixel_distance:.2f}\n\nEnter the actual distance in mm:",
            minvalue=0.001
        )
        
        if mm_distance is None:
            self.clear_points()
            return
        
        self.mm_per_pixel = mm_distance / pixel_distance
        
        messagebox.showinfo(
            "Calibration Complete",
            f"Calibration successful!\n\n"
            f"Pixel distance: {pixel_distance:.2f} pixels\n"
            f"Real distance: {mm_distance:.2f} mm\n"
            f"Scale: {self.mm_per_pixel:.6f} mm/pixel"
        )
        
        self.measure_btn.config(state=tk.NORMAL)
        self.status_label.config(text="Calibration complete. Click 'Measure' to measure distances.")
        self.mode = None
    
    def complete_measurement(self):
        if self.mm_per_pixel is None:
            messagebox.showwarning("Not Calibrated", "Please calibrate first!")
            self.clear_points()
            return
        
        pixel_distance = self.calculate_distance(self.points[0], self.points[1])
        mm_distance = pixel_distance * self.mm_per_pixel
        
        messagebox.showinfo(
            "Measurement Result",
            f"Distance: {mm_distance:.2f} mm\n"
            f"({pixel_distance:.2f} pixels)"
        )
        
        self.status_label.config(text=f"Last measurement: {mm_distance:.2f} mm. Click 'Measure' to measure again.")
        self.mode = None


def main():
    root = tk.Tk()
    root.geometry("900x700")
    app = ImageMeasurementApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()

