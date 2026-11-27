"""Draws the 1024x500 Google Play feature graphic.

Usage:  python3 tool/make_feature_graphic.py     (macOS with PyObjC, for Hindi text)
Writes  store_listing/play_feature_graphic_1024x500.png

The scene is the same artwork as the app icon (tool/make_icon.py). The words
are drawn with macOS's text engine so Hindi letters join correctly.
"""
import tempfile
from pathlib import Path

from PIL import Image

import make_icon as icon

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "store_listing" / "play_feature_graphic_1024x500.png"
W, H = 1024, 500

# (text, font, size, colour, x, top)
GOLD = (1.0, 0.80, 0.42)
WHITE = (1.0, 1.0, 1.0)
SOFT = (1.0, 1.0, 1.0, 0.92)
LINES = [
    ("उत्तराखंड", "DevanagariSangamMN-Bold", 66, WHITE, 52, 54),
    ("परीक्षा साथी", "DevanagariSangamMN-Bold", 66, WHITE, 52, 128),
    ("Uttarakhand Exam Saathi", "HelveticaNeue-Bold", 29, GOLD, 54, 218),
    ("Unified preparation and last-minute revision", "HelveticaNeue-Medium", 22, SOFT, 54, 276),
    ("Hindi-first  •  Uttarakhand-only  •  Works offline", "HelveticaNeue", 19, SOFT, 54, 312),
    ("हिंदी-प्रथम  •  केवल उत्तराखंड  •  बिना इंटरनेट भी", "DevanagariSangamMN", 19, SOFT, 54, 345),
]


def text_layer():
    """Draws the words with macOS's text engine (correct Hindi shaping)."""
    from AppKit import (NSBitmapImageRep, NSColor, NSDeviceRGBColorSpace, NSFont,
                        NSFontAttributeName, NSForegroundColorAttributeName,
                        NSGraphicsContext, NSAttributedString, NSMakePoint,
                        NSMakeSize, NSPNGFileType, NSShadow, NSShadowAttributeName)
    rep = NSBitmapImageRep.alloc().initWithBitmapDataPlanes_pixelsWide_pixelsHigh_bitsPerSample_samplesPerPixel_hasAlpha_isPlanar_colorSpaceName_bytesPerRow_bitsPerPixel_(
        None, W, H, 8, 4, True, False, NSDeviceRGBColorSpace, 0, 0)
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.setCurrentContext_(NSGraphicsContext.graphicsContextWithBitmapImageRep_(rep))
    for text, face, size, rgb, x, top in LINES:
        shadow = NSShadow.alloc().init()
        shadow.setShadowColor_(NSColor.colorWithCalibratedWhite_alpha_(0, 0.45))
        shadow.setShadowBlurRadius_(7)
        shadow.setShadowOffset_(NSMakeSize(0, -2))
        color = NSColor.colorWithCalibratedRed_green_blue_alpha_(
            rgb[0], rgb[1], rgb[2], rgb[3] if len(rgb) > 3 else 1.0)
        font = NSFont.fontWithName_size_(face, size) or NSFont.boldSystemFontOfSize_(size)
        attrs = {NSFontAttributeName: font, NSForegroundColorAttributeName: color,
                 NSShadowAttributeName: shadow}
        string = NSAttributedString.alloc().initWithString_attributes_(text, attrs)
        height = string.size().height
        string.drawAtPoint_(NSMakePoint(x, H - top - height))
    NSGraphicsContext.restoreGraphicsState()
    data = rep.representationUsingType_properties_(NSPNGFileType, {})
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "text.png"
        data.writeToFile_atomically_(str(path), True)
        return Image.open(path).convert("RGBA")


def scene():
    # Sky, then the icon's sun, peaks and book scaled to fit the right side.
    s, tx, ty = 0.74, 366, -174
    tf = lambda x, y: (x * s + tx, y * s + ty)
    bg = icon.background(1024).resize((1024, 1024), Image.LANCZOS)
    fg = icon.foreground(1024, tf)
    return Image.alpha_composite(bg, fg).crop((0, 0, W, H))


def main():
    cache = Path(tempfile.gettempdir()) / "feature_scene.png"
    if cache.exists():
        img = Image.open(cache).convert("RGBA")
    else:
        img = scene()
        img.save(cache)
    img = Image.alpha_composite(img, text_layer())
    OUT.parent.mkdir(parents=True, exist_ok=True)
    img.convert("RGB").save(OUT, optimize=True)
    print("wrote", OUT)


if __name__ == "__main__":
    main()
