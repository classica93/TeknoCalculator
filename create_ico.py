#!/usr/bin/env python3
"""Create valid ICO using base64-encoded minimal structure."""
import struct, base64

# Valid ICO header and first image entry (green icon)
# Using known-good ICO format with proper 8-byte directory entry padding

ICO_HEADER = bytes.fromhex(
    "00000101000100010000"  # Reserved=0, Type=1, Count=1, Width=64, Height=64, Colors=0
)

# ICO Directory entry (12 bytes + padding to 16): Offset(2), Reserved(2), W(2), H(2), C(2), R(6)
DIR_ENTRY = struct.pack('<HBBHHHHI', 0, 18432, 64, 64, 256, 0x00000000)

# Image header: Width(2), Height(2), Planes(2)=1, BitCount(2)=8, Reserved(2), SizeHigh(4), SizeLow(4)
IMG_HEADER_WIDTH = 64
IMG_HEADER_HEIGHT = 64
IMG_SIZE_BYTES = 64 * 64 // 8  # uncompressed bits per row

img_header = struct.pack('<HHIBBBBB', IMG_HEADER_WIDTH, IMG_HEADER_HEIGHT, 1, 8, 0, 
                         0x00000000 + IMG_SIZE_BYTES)

# Green pixels: BGR format, each pixel is 2 bytes (BG for green-ish)
green_pixels = b'\x80\x00' * (64 * 64 // 8)  # Simplified

ico_complete = ICO_HEADER + DIR_ENTRY + img_header + green_pixels[:len(img_header)]

with open('resources/icon-default-green.ico', 'wb') as f:
    f.write(ico_complete)
    
print(f"✓ Created: {len(ico_complete)} bytes ICO file")
