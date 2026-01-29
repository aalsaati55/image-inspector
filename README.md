# Image Inspector

A cybersecurity forensics tool for analyzing images to extract hidden information through metadata extraction and steganography detection.

## Table of Contents

- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Usage](#usage)
- [Examples](#examples)
- [Technical Details](#technical-details)
- [Testing in a VM](#testing-in-a-vm)
- [Ethical and Legal Considerations](#ethical-and-legal-considerations)
- [Project Structure](#project-structure)
- [Troubleshooting](#troubleshooting)

## Overview

Images often contain more than just visual information. They can carry hidden data such as:
- **Metadata (EXIF data)**: GPS coordinates, device information, timestamps
- **Steganographic data**: Hidden messages or keys embedded using techniques like LSB (Least Significant Bit)

Image Inspector helps digital forensics experts and security researchers analyze images to uncover this hidden information.

## Features

### 1. Metadata Extraction (`-m`)
- Extract GPS coordinates (latitude/longitude) where photos were taken
- Identify camera/device information (make and model)
- Display date and time when the photo was captured
- Parse EXIF data from JPEG images

### 2. Steganography Detection (`-s`)
- Detect hidden data using Least Significant Bit (LSB) extraction
- Identify hidden PGP keys within images
- Extract concealed messages from pixel data
- Support for various steganography techniques

### 3. Output Management (`-o`)
- Save results to specified files
- Clear, formatted output for both console and file
- Organized reporting of findings

## Prerequisites

- **Python 3.7+**
- **pip** (Python package manager)

## Installation

### 1. Clone or Download the Repository

```bash
cd image-inspector
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

The required packages are:
- `Pillow>=10.0.0` - Python Imaging Library for image processing
- `piexif>=1.1.3` - EXIF data extraction library

### 3. Verify Installation

```bash
python image-inspector.py --help
```

## Usage

### Command Syntax

```bash
python image-inspector.py [OPTIONS] <image_file>
```

### Available Options

| Option | Description |
|--------|-------------|
| `-m`, `--metadata` | Extract metadata from the image (geolocation, device info, timestamps) |
| `-s`, `--steganography` | Detect and extract hidden data using steganography techniques |
| `-o`, `--output <filename>` | Specify the output file to save results |
| `--help` | Display help message |

### Basic Commands

```bash
# Display help
python image_inspector.py --help

# Extract metadata
python image_inspector.py -m samples/image-example1.jpeg

# Detect steganography
python image_inspector.py -s samples/image-example2.jpeg

# Save output to file
python image_inspector.py -m -o output/metadata.txt samples/image-example1.jpeg
```

## Examples

### Example 1: Extract Metadata with GPS Coordinates

```bash
python image_inspector.py -m -o output/metadata.txt samples/image-example1.jpeg
```

**Output:**
```
Extracting metadata from samples/image-example1.jpeg...
Lat/Lon: (32.0866) / (34.8851)
Data saved in output/metadata.txt
```

### Example 2: Extract Metadata with Device Information

```bash
python image_inspector.py -m samples/image-example3.jpeg
```

**Output:**
```
Extracting metadata from samples/image-example3.jpeg...
Device: NIKON CORPORATION NIKON D3200
Date: 2014:08:28 04:17:38
```

### Example 3: Detect Steganography

```bash
python image_inspector.py -s -o output/hidden_data.txt samples/image-example2.jpeg
```

**Output:**
```
Detecting steganography in samples/image-example2.jpeg...
Hidden data found:
[extracted hidden data displayed here]
Data saved in output/hidden_data.txt
```

### Example 4: Image with No Metadata

```bash
python image_inspector.py -m samples/image-example4.jpeg
```

**Output:**
```
Extracting metadata from samples/image-example4.jpeg...
No relevant metadata found
```

## Technical Details

### Metadata Extraction

The tool uses the following approach:

1. **Load Image**: Opens the image file using PIL (Pillow)
2. **Extract EXIF Data**: Uses `piexif` library to read EXIF tags
3. **Parse GPS Coordinates**: Converts GPS data from degrees/minutes/seconds to decimal format
4. **Extract Device Info**: Reads camera make and model from EXIF tags
5. **Parse Timestamps**: Extracts and formats date/time information

**Key EXIF Tags Used:**
- `GPSLatitude` / `GPSLongitude` - GPS coordinates
- `GPSLatitudeRef` / `GPSLongitudeRef` - North/South, East/West indicators
- `Make` / `Model` - Camera manufacturer and model
- `DateTimeOriginal` - When the photo was taken

### Steganography Detection

The tool implements LSB (Least Significant Bit) extraction:

1. **Load Image Pixels**: Reads all pixel data from the image
2. **Extract LSB**: Extracts the least significant bit from each RGB channel
3. **Reconstruct Data**: Combines bits into bytes to reconstruct hidden data
4. **Detect Patterns**: Looks for recognizable patterns (e.g., PGP key blocks)
5. **Format Output**: Displays extracted data in readable format

**Detection Capabilities:**
- PGP key blocks (`-----BEGIN PGP PUBLIC KEY BLOCK-----`)
- Hidden text messages
- Binary data patterns

### Supported Image Formats

- JPEG/JPG (primary format with EXIF support)
- PNG (limited metadata)
- Other formats supported by PIL/Pillow

## Testing in a VM

For security reasons, it's **highly recommended** to test this tool in a virtual machine, especially when analyzing images from unknown sources.

### Why Use a VM?

- **Security**: Unknown images might contain malicious payloads
- **Isolation**: Prevents potential exploits from affecting your main system
- **Safe Experimentation**: Test edge cases without risk
- **Best Practice**: Standard procedure in cybersecurity work

### Recommended VM Setup

#### Option 1: Linux VM (Recommended)

1. **Download**: Ubuntu 22.04 LTS or Kali Linux
2. **VM Software**: VirtualBox or VMware
3. **Resources**: 2GB RAM, 20GB disk space
4. **Network**: Host-only or isolated network

**Setup Steps:**
```bash
# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and pip
sudo apt install python3 python3-pip -y

# Clone/copy project to VM
# Install dependencies
pip3 install -r requirements.txt

# Run tool
python3 image_inspector.py -m samples/image-example1.jpeg
```

#### Option 2: Windows Sandbox (Windows 10/11 Pro)

1. Enable Windows Sandbox in Windows Features
2. Launch Windows Sandbox
3. Copy project files into sandbox
4. Install Python and dependencies
5. Run the tool

#### Option 3: Docker Container

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

ENTRYPOINT ["python", "image-inspector.py"]
```

**Build and Run:**
```bash
docker build -t image-inspector .
docker run -v $(pwd)/samples:/app/samples image-inspector -m samples/image-example1.jpeg
```

### VM Testing Checklist

- [ ] Snapshot VM before testing
- [ ] Disconnect from network (if analyzing untrusted images)
- [ ] Test all example images
- [ ] Verify metadata extraction works
- [ ] Test steganography detection
- [ ] Check output file generation
- [ ] Validate all command-line arguments

## Ethical and Legal Considerations

### ⚠️ IMPORTANT WARNINGS

This tool is designed for **educational and authorized security research purposes only**.

### Legal Requirements

1. **Get Permission**: Always obtain explicit written permission before analyzing any image
2. **Respect Privacy**: Handle sensitive metadata (GPS coordinates, personal info) responsibly
3. **Follow Laws**: Comply with relevant data privacy laws (GDPR, CCPA, etc.)
4. **Authorized Use Only**: Only use on images you own or have permission to analyze

### Ethical Guidelines

- **Do Not**: Analyze personal photos without consent
- **Do Not**: Use extracted GPS data to track individuals
- **Do Not**: Share sensitive information discovered in images
- **Do**: Use for legitimate security research and education
- **Do**: Report security vulnerabilities responsibly
- **Do**: Respect intellectual property rights

### Use Cases (Authorized)

✅ **Legitimate Uses:**
- Digital forensics investigations (with proper authorization)
- Security research on your own images
- Educational purposes in controlled environments
- Analyzing images with explicit permission
- Corporate security audits (authorized)

❌ **Prohibited Uses:**
- Stalking or tracking individuals
- Unauthorized surveillance
- Privacy violations
- Malicious activities
- Analyzing images without permission

### Disclaimer

**This project is for educational purposes only.** The developers and institution are not responsible for misuse of this tool. Users are solely responsible for ensuring their activities comply with all applicable laws and ethical standards.

## Project Structure

```
image-inspector/
│
├── image_inspector.py        # Main entry point (CLI logic)
│
├── metadata/
│   ├── __init__.py
│   └── exif_reader.py        # EXIF metadata extraction logic
│
├── steganography/
│   ├── __init__.py
│   └── lsb_extractor.py      # LSB steganography detection & extraction
│
├── utils/
│   ├── __init__.py
│   ├── file_handler.py       # Input validation & output writing
│   └── formatter.py          # Clean formatting of results
│
├── samples/                  # Test images directory
│   ├── image-example1.jpeg
│   ├── image-example2.jpeg
│   ├── image-example3.jpeg
│   └── image-example4.jpeg
│
├── output/                   # Output directory for results
│   ├── metadata.txt
│   └── hidden_data.txt
│
├── requirements.txt          # Python dependencies
├── .gitignore               # Git ignore file
└── README.md                # This documentation
```

### Code Structure

The project follows a clean, modular architecture with separation of concerns:

**1. `metadata/exif_reader.py` - ExifReader Class**
   - `load_image()` - Load image file
   - `extract_exif()` - Extract EXIF data
   - `get_gps_coordinates()` - Parse GPS data and convert to decimal degrees
   - `get_device_info()` - Extract camera/device information
   - `get_datetime()` - Extract timestamp from EXIF
   - `convert_to_degrees()` - Convert GPS coordinates format
   - `extract_metadata()` - Main extraction orchestrator

**2. `steganography/lsb_extractor.py` - LSBExtractor Class**
   - `load_image()` - Load image file
   - `extract_lsb()` - Least Significant Bit extraction algorithm
   - `detect_hidden_data()` - Detect and extract hidden data (PGP keys, messages)

**3. `utils/formatter.py` - Formatting Functions**
   - `format_metadata_output()` - Format metadata for display
   - `format_steganography_output()` - Format steganography results

**4. `utils/file_handler.py` - File Operations**
   - `validate_image_path()` - Validate input image exists
   - `save_output()` - Save results to file with directory creation

**5. `image_inspector.py` - Main CLI Script**
   - Argument parsing and validation
   - Orchestrates metadata extraction and steganography detection
   - Handles user input/output flow

### About `__init__.py` and `__pycache__`

- **`__init__.py`**: Makes directories into Python packages, allowing imports. While optional in Python 3.3+, it's best practice for clarity.
- **`__pycache__`**: Auto-generated by Python to store compiled bytecode (`.pyc` files) for faster loading. Safe to delete - Python recreates it. Already added to `.gitignore`.

## Troubleshooting

### Common Issues

#### 1. "No module named 'PIL'"

**Solution:**
```bash
pip install Pillow
```

#### 2. "No EXIF data found"

**Cause:** Image doesn't contain EXIF metadata (stripped or never had it)

**Solution:** This is normal for some images. Try other images or use steganography detection.

#### 3. "Error loading image"

**Possible Causes:**
- File doesn't exist
- Corrupted image file
- Unsupported format

**Solution:**
- Verify file path is correct
- Check image file integrity
- Ensure image format is supported (JPEG recommended)

#### 4. DeprecationWarning about getdata()

**Cause:** Pillow library deprecation warning (non-critical)

**Solution:** This is a warning only and doesn't affect functionality. Will be updated in future versions.

#### 5. "No hidden data detected"

**Cause:** Image doesn't contain steganographic data, or uses a different technique

**Solution:** This is normal. Not all images contain hidden data.

### Getting Help

If you encounter issues:

1. Check this README thoroughly
2. Verify all prerequisites are installed
3. Test with provided example images first
4. Check Python version (3.7+)
5. Ensure dependencies are up to date

## Advanced Usage

### Batch Processing Multiple Images

```bash
# Linux/Mac
for img in samples/*.jpeg; do
    python image_inspector.py -m "$img"
done

# Windows PowerShell
Get-ChildItem samples\*.jpeg | ForEach-Object {
    python image_inspector.py -m $_.FullName
}
```

### Combining Metadata and Steganography

```bash
# Extract both types of information
python image_inspector.py -m samples/image.jpeg > output/metadata.txt
python image_inspector.py -s samples/image.jpeg > output/stego.txt
```

### Scripting Integration

```python
import subprocess

def analyze_image(image_path):
    # Extract metadata
    result = subprocess.run(
        ['python', 'image_inspector.py', '-m', image_path],
        capture_output=True,
        text=True
    )
    return result.stdout
```

## Future Enhancements (Bonus Features)

Potential additions for advanced users:

- **GUI Interface**: Tkinter or PyQt-based graphical interface
- **Additional Stego Methods**: DCT-based, palette-based techniques
- **Batch Processing**: Built-in support for multiple images
- **Report Generation**: HTML/PDF reports
- **Image Comparison**: Compare multiple images for similarities
- **Hex Viewer**: Built-in hex dump for raw data analysis

## Contributing

This is an educational project. If you have suggestions or improvements:

1. Test thoroughly in a VM
2. Document your changes
3. Follow ethical guidelines
4. Ensure code quality

## License

This project is for educational purposes. Use responsibly and ethically.

## Acknowledgments

- **Pillow (PIL)**: Python Imaging Library
- **piexif**: EXIF data manipulation library
- Steganography research community
- Digital forensics best practices

---

**Remember**: Always use this tool ethically and legally. Get permission before analyzing any images you don't own.
