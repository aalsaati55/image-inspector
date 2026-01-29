import os


def validate_image_path(image_path):
    """Validate that the image file exists."""
    if not os.path.exists(image_path):
        return False, f"Error: Image file '{image_path}' not found"
    return True, None


def save_output(output_text, filename):
    """Save output to a file."""
    try:
        output_dir = os.path.dirname(filename)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)
        
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(output_text)
        print(f"Data saved in {filename}")
        return True
    except Exception as e:
        print(f"Error saving output: {e}")
        return False
