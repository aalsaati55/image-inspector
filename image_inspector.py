#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import argparse
import sys
import io

# Set UTF-8 encoding for stdout to handle special characters
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

from metadata.exif_reader import ExifReader
from steganography.lsb_extractor import LSBExtractor
from utils.formatter import format_metadata_output, format_steganography_output
from utils.file_handler import validate_image_path, save_output


def main():
    parser = argparse.ArgumentParser(
        description='Image Inspector - Extract metadata and detect steganography in images',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog='''
Welcome to Image Inspector

OPTIONS:
    -m  Metadata          Extract metadata from the image (e.g., geolocation, device info)
    -s  Steganography     Detect and extract hidden data from the image using steganography techniques
    -o  "FileName"        Specify the file name to save output
    --help                Display this help message

Examples:
    python image_inspector.py -m -o output/metadata.txt samples/image-example1.jpeg
    python image_inspector.py -s -o output/hidden_data.txt samples/image-example2.jpeg
        '''
    )
    
    parser.add_argument('-m', '--metadata', action='store_true',
                        help='Extract metadata from the image')
    parser.add_argument('-s', '--steganography', action='store_true',
                        help='Detect and extract hidden data using steganography')
    parser.add_argument('-o', '--output', type=str,
                        help='Output file name to save results')
    parser.add_argument('image', nargs='?', help='Path to the image file')
    
    args = parser.parse_args()
    
    if not args.image:
        parser.print_help()
        sys.exit(1)
    
    valid, error_msg = validate_image_path(args.image)
    if not valid:
        print(error_msg)
        sys.exit(1)
    
    if not args.metadata and not args.steganography:
        print("Error: Please specify either -m (metadata) or -s (steganography)")
        parser.print_help()
        sys.exit(1)
    
    output_text = ""
    
    if args.metadata:
        print(f"Extracting metadata from {args.image}...")
        reader = ExifReader(args.image)
        metadata = reader.extract_metadata()
        output_text = format_metadata_output(metadata)
        print(output_text)
    
    if args.steganography:
        print(f"Detecting steganography in {args.image}...")
        extractor = LSBExtractor(args.image)
        result = extractor.detect_hidden_data()
        output_text = format_steganography_output(result)
        print(output_text)
    
    if args.output:
        save_output(output_text, args.output)


if __name__ == '__main__':
    main()
