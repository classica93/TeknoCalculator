#!/usr/bin/env python3
"""Convert SVG icon to Windows ICO format with multiple sizes."""

from PIL import Image
import os

SVG_PATH = "resources/icon.svg"
ICO_PATH = "resources/icon.ico"

def main():
    if not os.path.exists(SVG_PATH):
        print(f"SVG file not found: {SVG_PATH}")
        return
    
    print(f"Converting SVG to ICO: {SVG_PATH} -> {ICO_PATH}")
    
    # Open the SVG image
    img = Image.open(SVG_PATH)
    
    # Save as ICO with multiple standard sizes
    sizes = [(16, 16), (32, 32), (48, 48), (64, 64)]
    img.save(ICO_PATH, 'ICO', sizes=sizes)
    
    print(f"Successfully created ICO file: {ICO_PATH}")

if __name__ == "__main__":
    main()
