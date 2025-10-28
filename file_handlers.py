"""
File Handling Module for Document Processing

This module provides functionality for processing various file types
including code files, PDFs, and Word documents. It extracts text content
from different file formats for further processing.

Features:
- Code file processing (.py, .js, .java, .cpp, .c, .html, .css)
- PDF text extraction using PyPDFLoader
- Word document (.docx) text extraction using python-docx
- Error handling and encoding support
- Asynchronous processing

Usage:
Import the handler functions and use them with file paths:

```python
from file_handlers import handle_code_file, handle_pdf_file, handle_docx_file

# Process different file types
code_content = handle_code_file("script.py")
pdf_content = handle_pdf_file("document.pdf")
docx_content = handle_docx_file("document.docx")
```
"""

import os
import logging
from typing import Optional

# Configure logging
logger = logging.getLogger(__name__)

def handle_code_file(file_path: str) -> Optional[str]:
    """
    Handle code source file processing, extracting content as plain text.

    Supports multiple programming languages and formats.

    Args:
        file_path: Path to the code file

    Returns:
        Extracted code as text or None if processing fails

    Supported formats:
    - Python (.py)
    - JavaScript (.js)
    - Java (.java)
    - C++ (.cpp)
    - C (.c)
    - HTML (.html)
    - CSS (.css)
    """
    supported_extensions = (".py", ".js", ".java", ".cpp", ".c", ".html", ".css")

    if not file_path.endswith(supported_extensions):
        return None

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            code_text = f.read()
        return code_text
    except UnicodeDecodeError as e:
        logger.error(f"Encoding error processing code file {file_path}: {str(e)}")
        return None
    except Exception as e:
        logger.error(f"Error processing code file {file_path}: {str(e)}")
        return None

def handle_pdf_file(file_path: str) -> Optional[str]:
    """
    Handle PDF file processing, extracting text content.

    Uses PyPDFLoader for text extraction from PDF documents.

    Args:
        file_path: Path to the PDF file

    Returns:
        Extracted text content or None if processing fails
    """
    if not file_path.endswith(".pdf"):
        return None

    try:
        # Import here to avoid dependency issues if not installed
        from langchain_community.document_loaders import PyPDFLoader

        loader = PyPDFLoader(file_path)
        documents = loader.load()
        pdf_text = "\n".join([doc.page_content for doc in documents])
        return pdf_text
    except ImportError:
        logger.error("PyPDFLoader not available. Install langchain-community to process PDFs.")
        return None
    except Exception as e:
        logger.error(f"Error processing PDF file {file_path}: {str(e)}")
        return None

def handle_docx_file(file_path: str) -> Optional[str]:
    """
    Handle Word document (.docx) processing, extracting text content.

    Uses python-docx library for text extraction from Word documents.

    Args:
        file_path: Path to the Word document

    Returns:
        Extracted text content or None if processing fails
    """
    if not file_path.endswith(".docx"):
        return None

    try:
        # Import here to avoid dependency issues if not installed
        from docx import Document as DocxDocument

        doc = DocxDocument(file_path)
        docx_text = "\n".join([para.text for para in doc.paragraphs if para.text])
        return docx_text
    except ImportError:
        logger.error("python-docx not available. Install python-docx to process Word documents.")
        return None
    except Exception as e:
        logger.error(f"Error processing Word document {file_path}: {str(e)}")
        return None

def get_file_type(file_path: str) -> str:
    """
    Determine the file type based on file extension.

    Args:
        file_path: Path to the file

    Returns:
        File type category ('code', 'pdf', 'docx', 'unknown')
    """
    _, ext = os.path.splitext(file_path)
    ext = ext.lower()

    if ext in (".py", ".js", ".java", ".cpp", ".c", ".html", ".css"):
        return "code"
    elif ext == ".pdf":
        return "pdf"
    elif ext == ".docx":
        return "docx"
    else:
        return "unknown"