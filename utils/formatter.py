def format_metadata_output(metadata):
    """Format metadata for display."""
    if 'error' in metadata:
        return metadata['error']
    
    output = []
    
    if 'latitude' in metadata and 'longitude' in metadata:
        output.append(f"Lat/Lon: ({metadata['latitude']:.4f}) / ({metadata['longitude']:.4f})")
    
    if 'device' in metadata:
        output.append(f"Device: {metadata['device']}")
    
    if 'datetime' in metadata:
        output.append(f"Date: {metadata['datetime']}")
    
    return '\n'.join(output) if output else 'No metadata found'


def format_steganography_output(result):
    """Format steganography detection results for display."""
    if 'error' in result:
        return result['error']
    
    if 'pgp_key' in result:
        output = "PGP Key Block Detected!\n"
        output += "="*60 + "\n"
        output += result['pgp_key']
        return output
    
    if 'hidden_data' in result:
        return f"Hidden data found:\n{result['hidden_data']}"
    
    return 'No hidden data detected'
