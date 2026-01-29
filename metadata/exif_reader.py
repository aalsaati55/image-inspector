from PIL import Image
import piexif


class ExifReader:
    """Extract EXIF metadata from images including GPS coordinates and device info."""
    
    def __init__(self, image_path):
        self.image_path = image_path
        self.image = None
        self.exif_data = None
        
    def load_image(self):
        """Load the image file."""
        try:
            self.image = Image.open(self.image_path)
            return True
        except Exception as e:
            print(f"Error loading image: {e}")
            return False
    
    def extract_exif(self):
        """Extract EXIF data from the image."""
        try:
            exif_dict = piexif.load(self.image_path)
            return exif_dict
        except Exception as e:
            print(f"No EXIF data found or error reading EXIF: {e}")
            return None
    
    def convert_to_degrees(self, value):
        """Convert GPS coordinates to degrees in float format."""
        d = float(value[0][0]) / float(value[0][1])
        m = float(value[1][0]) / float(value[1][1])
        s = float(value[2][0]) / float(value[2][1])
        return d + (m / 60.0) + (s / 3600.0)
    
    def get_gps_coordinates(self, exif_dict):
        """Extract GPS coordinates from EXIF data."""
        if not exif_dict or 'GPS' not in exif_dict:
            return None, None
        
        gps_info = exif_dict['GPS']
        
        try:
            lat = None
            lon = None
            
            if piexif.GPSIFD.GPSLatitude in gps_info and piexif.GPSIFD.GPSLatitudeRef in gps_info:
                lat = self.convert_to_degrees(gps_info[piexif.GPSIFD.GPSLatitude])
                if gps_info[piexif.GPSIFD.GPSLatitudeRef] == b'S':
                    lat = -lat
            
            if piexif.GPSIFD.GPSLongitude in gps_info and piexif.GPSIFD.GPSLongitudeRef in gps_info:
                lon = self.convert_to_degrees(gps_info[piexif.GPSIFD.GPSLongitude])
                if gps_info[piexif.GPSIFD.GPSLongitudeRef] == b'W':
                    lon = -lon
            
            return lat, lon
        except Exception as e:
            print(f"Error extracting GPS coordinates: {e}")
            return None, None
    
    def get_device_info(self, exif_dict):
        """Extract device information from EXIF data."""
        if not exif_dict or '0th' not in exif_dict:
            return None, None
        
        exif_0th = exif_dict['0th']
        
        make = exif_0th.get(piexif.ImageIFD.Make, b'').decode('utf-8', errors='ignore').strip()
        model = exif_0th.get(piexif.ImageIFD.Model, b'').decode('utf-8', errors='ignore').strip()
        
        return make, model
    
    def get_datetime(self, exif_dict):
        """Extract date and time from EXIF data."""
        if not exif_dict or 'Exif' not in exif_dict:
            return None
        
        exif_data = exif_dict['Exif']
        datetime_str = exif_data.get(piexif.ExifIFD.DateTimeOriginal, b'').decode('utf-8', errors='ignore')
        
        if not datetime_str and '0th' in exif_dict:
            datetime_str = exif_dict['0th'].get(piexif.ImageIFD.DateTime, b'').decode('utf-8', errors='ignore')
        
        return datetime_str if datetime_str else None
    
    def extract_metadata(self):
        """Extract all metadata from the image."""
        if not self.load_image():
            return None
        
        exif_dict = self.extract_exif()
        
        if not exif_dict:
            return {
                'error': 'No metadata found in image'
            }
        
        lat, lon = self.get_gps_coordinates(exif_dict)
        make, model = self.get_device_info(exif_dict)
        datetime = self.get_datetime(exif_dict)
        
        metadata = {}
        
        if lat is not None and lon is not None:
            metadata['latitude'] = lat
            metadata['longitude'] = lon
        
        if make or model:
            device = f"{make} {model}".strip()
            if device:
                metadata['device'] = device
        
        if datetime:
            metadata['datetime'] = datetime
        
        return metadata if metadata else {'error': 'No relevant metadata found'}
