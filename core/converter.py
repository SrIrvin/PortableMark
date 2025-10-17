import os
import markdown2
from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from html.parser import HTMLParser

def convert_md_to_pdf(md_path: str, stylesheet) -> str:
    """Convierte un archivo Markdown a PDF usando un stylesheet de reportlab."""
    with open(md_path, "r", encoding="utf-8") as f:
        md_text = f.read()

    html_content = markdown2.markdown(md_text, extras=["fenced-code-blocks", "tables"])

    output_pdf = os.path.splitext(md_path)[0] + ".pdf"
    doc = SimpleDocTemplate(output_pdf, pagesize=letter)
    
    story = []

    class MyHTMLParser(HTMLParser):
        def __init__(self, stylesheet):
            super().__init__()
            self.stylesheet = stylesheet
            self.story = []
            self.current_style = self.stylesheet['p']
            self.in_table = False
            self.table_data = []
            self.current_row = []
            self.in_th = False

        def handle_starttag(self, tag, attrs):
            if tag == 'table':
                self.in_table = True
                self.table_data = []
            elif tag == 'tr':
                self.current_row = []
            elif tag == 'th':
                self.in_th = True
                self.current_style = self.stylesheet['th']
            elif tag == 'li':
                self.current_style = self.stylesheet['p']
            elif tag in self.stylesheet:
                self.current_style = self.stylesheet[tag]

        def handle_endtag(self, tag):
            if tag == 'table':
                self.in_table = False
                table = Table(self.table_data)
                table.setStyle(TableStyle([
                    ('GRID', (0,0), (-1,-1), 0.5, colors.grey),
                    ('BOX', (0,0), (-1,-1), 1, colors.black),
                    ('BACKGROUND', (0,0), (-1,0), colors.lightgrey),
                    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
                    ('ALIGN', (0,0), (-1,-1), 'LEFT'),
                    ('LEFTPADDING', (0,0), (-1,-1), 5),
                    ('RIGHTPADDING', (0,0), (-1,-1), 5),
                    ('TOPPADDING', (0,0), (-1,-1), 3),
                    ('BOTTOMPADDING', (0,0), (-1,-1), 3),
                    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.whitesmoke, colors.white]),
                ]))
                self.story.append(table)
            elif tag == 'tr':
                self.table_data.append(self.current_row)
            elif tag == 'th':
                self.in_th = False
                self.current_style = self.stylesheet['td']


        def handle_data(self, data):
            if data.strip():
                if self.in_table:
                    p = Paragraph(data, self.current_style)
                    self.current_row.append(p)
                else:
                    p = Paragraph(data, self.current_style)
                    self.story.append(p)

    parser = MyHTMLParser(stylesheet)
    parser.feed(html_content)
    story.extend(parser.story)

    doc.build(story)

    return output_pdf
