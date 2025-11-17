import fontforge
import psMat
from PIL import Image, ImageOps
import numpy as np

def create_font_from_handwritten_digits(output_font_name="HandwrittenFont.otf"):
    """
    Generates an OpenType font from a synthetic set of handwritten digit images.
    This function creates a font using FontForge and populates it with glyphs
    generated from simple, synthetic handwritten digit images.
    """

    font = fontforge.font()
    font.encoding = 'UnicodeFull'

    # Define a simple synthetic dataset of handwritten digits (0-9)
    # Each digit is represented as a 28x28 numpy array (grayscale).
    # In a real application, this would be replaced with actual image data.
    digit_data = {
        0: np.array([[0,0,0,0,0,0,0],[0,0,0,1,0,0,0],[0,0,1,0,1,0,0],[0,0,1,0,1,0,0],[0,0,1,0,1,0,0],[0,0,0,1,0,0,0],[0,0,0,0,0,0,0]]),
        1: np.array([[0,0,0,1,0,0,0],[0,0,1,1,0,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0]]),
        2: np.array([[0,0,1,1,0,0,0],[0,1,0,0,1,0,0],[0,0,0,0,1,0,0],[0,0,0,1,0,0,0],[0,0,1,0,0,0,0],[0,1,1,1,1,0,0],[0,0,0,0,0,0,0]]),
        3: np.array([[0,0,1,1,0,0,0],[0,1,0,0,1,0,0],[0,0,0,1,0,0,0],[0,0,1,1,0,0,0],[0,0,0,0,1,0,0],[0,1,0,0,1,0,0],[0,0,1,1,0,0,0]]),
        4: np.array([[0,0,0,1,0,0,0],[0,0,1,1,0,0,0],[0,1,0,1,0,0,0],[1,1,1,1,1,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0],[0,0,0,1,0,0,0]]),
        5: np.array([[0,1,1,1,1,0,0],[1,0,0,0,0,0,0],[1,1,1,1,0,0,0],[0,0,0,0,1,0,0],[0,0,0,0,1,0,0],[0,1,0,0,1,0,0],[0,0,1,1,0,0,0]]),
        6: np.array([[0,0,1,1,0,0,0],[0,1,0,0,1,0,0],[0,1,0,0,0,0,0],[0,1,1,1,1,0,0],[0,1,0,0,1,0,0],[0,1,0,0,1,0,0],[0,0,1,1,0,0,0]]),
        7: np.array([[1,1,1,1,1,0,0],[0,0,0,0,1,0,0],[0,0,0,1,0,0,0],[0,0,1,0,0,0,0],[0,0,1,0,0,0,0],[0,0,1,0,0,0,0],[0,0,1,0,0,0,0]]),
        8: np.array([[0,0,1,1,0,0,0],[0,1,0,0,1,0,0],[0,0,1,1,0,0,0],[0,0,0,1,0,0,0],[0,0,1,1,0,0,0],[0,1,0,0,1,0,0],[0,0,1,1,0,0,0]]),
        9: np.array([[0,0,1,1,0,0,0],[0,1,0,0,1,0,0],[0,0,1,1,1,0,0],[0,0,0,0,1,0,0],[0,0,0,0,1,0,0],[0,1,0,0,1,0,0],[0,0,1,1,0,0,0]])
    }

    for digit, data in digit_data.items():
        glyph = font.createChar(ord(str(digit)))  # Unicode code point for the digit
        img = Image.fromarray((data * 255).astype(np.uint8)) # Convert to PIL Image
        img = img.resize((64,64), Image.NEAREST) # Resize to a reasonable glyph size
        img = ImageOps.invert(img) # Invert colors (white on black to black on white)
        glyph.importImage(img)

        # Basic scaling and centering (adjust as needed)
        glyph.transform(psMat.scale(0.1))
        glyph.center()

    # Set font metadata (optional)
    font.fontname = "HandwrittenFont"
    font.familyname = "Handwritten"
    font.fullname = "Handwritten Font"

    # Generate the font file
    font.generate(output_font_name)
    print(f"Font '{output_font_name}' created successfully.")

if __name__ == "__main__":
    create_font_from_handwritten_digits()