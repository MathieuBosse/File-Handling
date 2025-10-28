# File Handling Module

A Python module for processing various document types including code files, PDFs, and Word documents. Extracts text content for further processing and analysis.

## Features

- Multi-format file processing (code, PDF, Word documents)
- Text extraction from different file types
- Error handling and encoding support
- Type detection and validation
- Optional dependency handling

## Skills Demonstrated

- File I/O operations in Python
- Exception handling and error management
- Type hinting and documentation
- Modular design with separate handler functions
- Cross-platform file path handling
- Logging integration

## Supported File Types

- **Code Files**: .py, .js, .java, .cpp, .c, .html, .css
- **PDF Documents**: .pdf (requires langchain-community)
- **Word Documents**: .docx (requires python-docx)

## Usage

```python
from file_handlers import handle_code_file, handle_pdf_file, handle_docx_file, get_file_type

# Process different file types
code_content = handle_code_file("script.py")
pdf_content = handle_pdf_file("document.pdf")
docx_content = handle_docx_file("document.docx")

# Check file type
file_type = get_file_type("document.pdf")  # Returns "pdf"
```

## Dependencies

```
langchain-community>=0.0.13  # For PDF processing
python-docx>=0.8.11         # For Word document processing
```

## Installation

```bash
pip install langchain-community python-docx
```

## API Reference

### handle_code_file(file_path: str) -> Optional[str]
Extracts text content from code source files.

### handle_pdf_file(file_path: str) -> Optional[str]
Extracts text content from PDF documents using PyPDFLoader.

### handle_docx_file(file_path: str) -> Optional[str]
Extracts text content from Word documents using python-docx.

### get_file_type(file_path: str) -> str
Returns the file type category ('code', 'pdf', 'docx', 'unknown').