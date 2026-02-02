from PIL import Image
import re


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
    
    def check_raw_file_data(self):
        """Check for hidden data in raw file bytes (JPEG comments, metadata)."""
        try:
            with open(self.image_path, 'rb') as f:
                raw_data = f.read()
            
            # Search for PGP markers in raw bytes
            pgp_markers = [
                (b'-----BEGIN PGP PUBLIC KEY BLOCK-----', b'-----END PGP PUBLIC KEY BLOCK-----'),
                (b'-----BEGIN PGP PRIVATE KEY BLOCK-----', b'-----END PGP PRIVATE KEY BLOCK-----'),
                (b'-----BEGIN PGP MESSAGE-----', b'-----END PGP MESSAGE-----')
            ]
            
            for start_marker, end_marker in pgp_markers:
                if start_marker in raw_data:
                    start_idx = raw_data.find(start_marker)
                    end_idx = raw_data.find(end_marker, start_idx)
                    if end_idx != -1:
                        pgp_block = raw_data[start_idx:end_idx + len(end_marker)]
                        try:
                            pgp_text = pgp_block.decode('utf-8', errors='ignore')
                            return {'pgp_key': pgp_text, 'type': 'PGP Key Block', 'method': 'File Metadata'}
                        except:
                            pass
            
            return None
        except Exception as e:
            return None
    
    def detect_hidden_data(self):
        """Detect hidden data in the image."""
        # First, check raw file data (JPEG comments, metadata)
        raw_result = self.check_raw_file_data()
        if raw_result and 'pgp_key' in raw_result:
            return raw_result
        
        # Then check LSB extraction
        extracted = self.extract_lsb()
        
        if not extracted:
            return {'error': 'No hidden data detected'}
        
        if isinstance(extracted, bytes):
            extracted = extracted.decode('utf-8', errors='ignore')
        
        # Search for PGP key blocks in the ENTIRE extracted data (no limit)
        # Check for both PUBLIC and PRIVATE key markers
        pgp_markers = [
            ('-----BEGIN PGP PUBLIC KEY BLOCK-----', '-----END PGP PUBLIC KEY BLOCK-----'),
            ('-----BEGIN PGP PRIVATE KEY BLOCK-----', '-----END PGP PRIVATE KEY BLOCK-----'),
            ('-----BEGIN PGP MESSAGE-----', '-----END PGP MESSAGE-----')
        ]
        
        for start_marker, end_marker in pgp_markers:
            if start_marker in extracted:
                start_idx = extracted.find(start_marker)
                if start_idx != -1:
                    end_idx = extracted.find(end_marker, start_idx)
                    if end_idx != -1:
                        # Extract the complete PGP block including end marker
                        pgp_key = extracted[start_idx:end_idx + len(end_marker)]
                        return {'pgp_key': pgp_key, 'type': 'PGP Key Block', 'method': 'LSB Extraction'}
        
        # If no PGP key found, return printable data (show more for analysis)
        printable_data = ''.join(char for char in extracted if char.isprintable())
        
        if len(printable_data) > 20:
            # Return first 2000 chars to increase chance of showing embedded keys
            return {'hidden_data': printable_data[:2000], 'type': 'Hidden Text'}
        
        return {'error': 'No meaningful hidden data detected'}
