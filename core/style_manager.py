from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_LEFT, TA_CENTER, TA_RIGHT
import xml.etree.ElementTree as ET

def load_style(xml_path: str):
    """Carga los estilos desde un archivo XML."""
    stylesheet = getSampleStyleSheet()

    alignment_map = {
        'LEFT': TA_LEFT,
        'CENTER': TA_CENTER,
        'RIGHT': TA_RIGHT
    }

    if xml_path:
        try:
            tree = ET.parse(xml_path)
            root = tree.getroot()
            for para_style in root.findall('paraStyle'):
                name = para_style.get('name')
                fontName = para_style.get('fontName')
                fontSize = int(para_style.get('fontSize', 10))
                textColor = para_style.get('textColor', '#000000') # Default to black
                spaceAfter = int(para_style.get('spaceAfter', 6))
                alignment_str = para_style.get('alignment', 'LEFT')
                alignment = alignment_map.get(alignment_str.upper(), TA_LEFT)
                
                if name in stylesheet:
                    style = stylesheet[name]
                    style.fontName = fontName
                    style.fontSize = fontSize
                    style.textColor = HexColor(textColor)
                    style.spaceAfter = spaceAfter
                    style.alignment = alignment
                else:
                    style = ParagraphStyle(
                        name,
                        fontName=fontName,
                        fontSize=fontSize,
                        textColor=HexColor(textColor),
                        spaceAfter=spaceAfter,
                        alignment=alignment
                    )
                    stylesheet.add(style)
        except (FileNotFoundError, ET.ParseError):
            pass  # Use default stylesheet

    return stylesheet