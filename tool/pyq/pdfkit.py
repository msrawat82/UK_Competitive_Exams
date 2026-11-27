"""macOS PDFKit/Vision helpers (no third-party packages): page text, page images, OCR."""
import objc
from Foundation import NSURL, NSData
import AppKit

objc.loadBundle('PDFKit', globals(), bundle_path='/System/Library/Frameworks/PDFKit.framework')
objc.loadBundle('Vision', globals(), bundle_path='/System/Library/Frameworks/Vision.framework')
PDFDocument = objc.lookUpClass('PDFDocument')
VNRecognizeTextRequest = objc.lookUpClass('VNRecognizeTextRequest')
VNImageRequestHandler = objc.lookUpClass('VNImageRequestHandler')


def open_pdf(path):
    return PDFDocument.alloc().initWithURL_(NSURL.fileURLWithPath_(path))


def page_texts(path):
    doc = open_pdf(path)
    if doc is None:
        return []
    return [(doc.pageAtIndex_(i).string() or "") for i in range(doc.pageCount())]


def render_page(path, index, scale=2.2):
    """PNG bytes of one page (0-based)."""
    rep = AppKit.NSPDFImageRep.imageRepWithData_(NSData.dataWithContentsOfFile_(path))
    rep.setCurrentPage_(index)
    b = rep.bounds()
    w, h = int(b.size.width * scale), int(b.size.height * scale)
    bmp = AppKit.NSBitmapImageRep.alloc().initWithBitmapDataPlanes_pixelsWide_pixelsHigh_bitsPerSample_samplesPerPixel_hasAlpha_isPlanar_colorSpaceName_bytesPerRow_bitsPerPixel_(
        None, w, h, 8, 4, True, False, AppKit.NSDeviceRGBColorSpace, 0, 0)
    AppKit.NSGraphicsContext.saveGraphicsState()
    AppKit.NSGraphicsContext.setCurrentContext_(AppKit.NSGraphicsContext.graphicsContextWithBitmapImageRep_(bmp))
    AppKit.NSColor.whiteColor().set()
    AppKit.NSRectFill(((0, 0), (w, h)))
    rep.drawInRect_(((0, 0), (w, h)))
    AppKit.NSGraphicsContext.restoreGraphicsState()
    return bmp.representationUsingType_properties_(AppKit.NSBitmapImageFileTypePNG, None)


def ocr(png_data, languages=("hi-IN", "en-US")):
    """Lines of text with boxes: [(text, x, y, w, h)], y measured from the top (0..1)."""
    req = VNRecognizeTextRequest.alloc().init()
    req.setRecognitionLevel_(0)  # accurate
    req.setRecognitionLanguages_(list(languages))
    req.setUsesLanguageCorrection_(True)
    handler = VNImageRequestHandler.alloc().initWithData_options_(png_data, None)
    res = handler.performRequests_error_([req], None)
    ok = res[0] if isinstance(res, tuple) else res
    if not ok:
        return []
    out = []
    for obs in req.results() or []:
        cand = obs.topCandidates_(1)
        if not cand:
            continue
        box = obs.boundingBox()
        out.append((str(cand[0].string()), box.origin.x, 1 - box.origin.y - box.size.height, box.size.width, box.size.height))
    return out
