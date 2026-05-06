# Automated Image Enhancement with OpenCV

<img src="assets/Figure_1.png">

A Python-based project for automated image processing and enhancement of t-shirt images using OpenCV. This tool applies image preprocessing techniques to improve image quality for computer vision tasks.

## Features

- **Batch Processing**: Automatically processes multiple images from a specified directory
- **Image Resizing**: Standardizes image dimensions to 224x224 pixels
- **Grayscale Conversion**: Converts images to grayscale for texture analysis
- **CLAHE Enhancement**: Applies Contrast Limited Adaptive Histogram Equalization to enhance texture and defect visibility
- **Efficiency Optimization**: Skips already processed images to save time
- **Visualization**: Generates comparison plots showing original vs processed images
- **Error Handling**: Gracefully handles corrupted or unreadable image files

## Installation

1. Clone or download this repository
2. Create a virtual environment (recommended):
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Requirements

- Python 3.7+
- Dependencies listed in `requirements.txt`:
  - opencv-python==4.13.0.92
  - matplotlib==3.10.9
  - numpy==2.4.4
  - pillow==12.2.0
  - And other supporting libraries

## Usage

1. Place your t-shirt images in the `dataset/tshirt/` directory (ensure they are .jpg files) for example dataset [Kaggle](https://www.kaggle.com/datasets/sunnykusawa/tshirts)
2. Run the main script:
   ```bash
   python main.py
   ```

3. Processed images will be saved in the `output_processed/` directory with "proc_" prefix
4. A visualization window will display showing original and processed image comparisons

## Project Structure

```
automated-image-enhancement-opencv/
├── main.py                 # Main processing script
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── assets/                # Additional assets (if any)
├── dataset/
│   └── tshirt/           # Input images directory
│       ├── 1.jpg
│       ├── 2.jpg
│       └── ...           # More image files
└── output_processed/      # Processed images output directory
    ├── proc_1.jpg
    ├── proc_2.jpg
    └── ...
```

## Configuration

You can modify the following parameters in `main.py`:

- `INPUT_FOLDER`: Path to input images (default: "dataset/tshirt/*.jpg")
- `OUTPUT_FOLDER`: Path for processed images (default: "output_processed/")
- `RESIZE_DIM`: Target image dimensions (default: (224, 224))

## Image Processing Pipeline

1. **Loading**: Reads images from the specified input directory
2. **Resizing**: Scales images to standard dimensions
3. **Grayscale Conversion**: Transforms RGB images to grayscale
4. **CLAHE Filtering**: Applies adaptive histogram equalization with:
   - Clip limit: 2.0
   - Tile grid size: (8, 8)
5. **Saving**: Outputs processed images with "proc_" prefix
6. **Visualization**: Displays sample comparisons using matplotlib

## Output

- Processed images saved as grayscale JPEG files
- Console output showing processing statistics
- Visual comparison plot (first 5 images by default)

## Notes

- The script automatically creates the output directory if it doesn't exist
- Already processed images are skipped to avoid redundant processing
- Images that fail to load are logged and skipped
- The visualization shows up to 5 sample pairs for quick inspection

## License

This project is open-source. Please check for any specific licensing requirements.

## Author

Faza Tegar Balintra