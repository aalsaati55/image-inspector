from PIL import Image


class LSBExtractor:
    """Detect and extract hidden data from images using LSB steganography technique."""
    
    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None
    
    def load_image(self):
        """Load the image file."""
        try:
            self.image = Image.open(self.image_path)
            return True
        except Exception as e:
            print(f"Error loading image: {e}")
            return False
    
    def extract_lsb(self):
        """Extract data using Least Significant Bit technique."""
        if not self.load_image():
            return None
        
        try:
            pixels = list(self.image.getdata())
            binary_data = ""
            
            for pixel in pixels:
                if isinstance(pixel, int):
                    r = pixel
                    binary_data += str(r & 1)
                elif len(pixel) >= 3:
                    r, g, b = pixel[:3]
                    binary_data += str(r & 1)
                    binary_data += str(g & 1)
                    binary_data += str(b & 1)
            
            all_bytes = []
            for i in range(0, len(binary_data), 8):
                byte = binary_data[i:i+8]
                if len(byte) == 8:
                    all_bytes.append(int(byte, 2))
            
            extracted_data = bytes(all_bytes)
            
            try:
                decoded = extracted_data.decode('utf-8', errors='ignore')
                return decoded
            except:
                return extracted_data
            
        except Exception as e:
            print(f"Error extracting LSB data: {e}")
            return None
    
    def detect_hidden_data(self):
        """Detect hidden data in the image."""
        extracted = self.extract_lsb()
        
        if not extracted:
            return {'error': 'No hidden data detected'}
        
        if isinstance(extracted, bytes):
            extracted = extracted.decode('utf-8', errors='ignore')
        
        if '-----BEGIN PGP' in extracted or '-----END PGP' in extracted:
            start_marker = '-----BEGIN PGP'
            end_marker = '-----END PGP'
            
            start_idx = extracted.find(start_marker)
            if start_idx != -1:
                end_idx = extracted.find(end_marker, start_idx)
                if end_idx != -1:
                    end_line_end = extracted.find('\n', end_idx)
                    if end_line_end == -1:
                        end_line_end = extracted.find('-----', end_idx + len(end_marker))
                        if end_line_end != -1:
                            end_line_end += 5
                        else:
                            end_line_end = len(extracted)
                    
                    pgp_key = extracted[start_idx:end_line_end].strip()
                    return {'pgp_key': pgp_key}
        
        printable_data = ''.join(char for char in extracted if char.isprintable())
        
        if len(printable_data) > 20:
            return {'hidden_data': printable_data[:1000]}
        
        return {'error': 'No meaningful hidden data detected'}
