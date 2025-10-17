## PortableMark

# md_to_pdf_converter 

## 1. Overview

This Python script converts a Markdown file to a PDF document, applying a custom XML style sheet for professional and executive-looking reports.

## 2. File Structure

The script is organized as follows:

```
md_to_pdf_converter/
├───core/                        # Main logic of the converter
│   ├───converter.py             # Handles the Markdown to PDF conversion
│   └───style_manager.py         # Manages the XML styles
├───styles/                      # XML style sheets for the PDF
│   └───executive.XML            # Default executive style
├───ui/                          # Graphical interface of the converter
│   └───file_selector.py         # UI for file selection
└───main.py                      # Entry point of the script
```

## 3. Dependencies

The script requires the following Python libraries:

-   `markdown`: To convert Markdown to HTML.
-   `weasyprint`: To convert HTML to PDF.
-   `tkinter`: For the graphical interface (usually included in Python).

They can be installed with the following command:

```bash
pip install markdown weasyprint
```

## 4. Usage

The script can be run in two ways:

**a) Graphical User Interface (UI):**

To use the graphical interface, simply run the script without arguments:

```bash
python3 main.py
```

A window will open where you can select the Markdown file and, optionally, a XML style sheet.

**b) Command Line Interface (CLI):**

To use it from the command line, provide the path to the Markdown file and, optionally, the path to a XML file:

```bash
python3 main.py [path_to_file.md] --XML [path_to_file.XML]
```

## 5. Style Customization

To customize the appearance of the PDF, you can modify the XML files in the `styles/` folder or create a new one. The `executive.XML` file contains the current style of the report.

##Version 0.0.3

-curenly we use xml stiles
