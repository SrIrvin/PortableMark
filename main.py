import argparse
import sys
from core.converter import convert_md_to_pdf
from core.style_manager import load_style
from ui.file_selector import run_ui

if __name__ == "__main__":
    if len(sys.argv) > 1:
        parser = argparse.ArgumentParser(description='Convert a Markdown file to PDF.')
        parser.add_argument('md_path', help='The path to the markdown file.')
        parser.add_argument('--style', help='The path to the XML style file.')
        args = parser.parse_args()

        style = load_style(args.style)
        output_pdf = convert_md_to_pdf(args.md_path, style)
        print(f"Successfully converted {args.md_path} to {output_pdf}")
    else:
        run_ui()