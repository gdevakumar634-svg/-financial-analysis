
"""FinanceAI - Multimodal file processing."""

from pathlib import Path
import io


def process_uploaded_file(uploaded_file):
    """
    Process uploaded PDF, TXT, MD and image files.

    Returns:
        {
            "type": file_type,
            "content": extracted_content
        }
    """

    filename = getattr(uploaded_file, "name", "uploaded_file")
    extension = Path(filename).suffix.lower()

    try:
        file_bytes = uploaded_file.getvalue()

        if not file_bytes:
            return {
                "type": extension.replace(".", "").upper(),
                "content": "The uploaded file is empty."
            }

        # Text files
        if extension in [".txt", ".md"]:
            try:
                content = file_bytes.decode("utf-8-sig")
            except UnicodeDecodeError:
                content = file_bytes.decode("latin-1")

            return {
                "type": extension.replace(".", "").upper(),
                "content": content
            }

        # PDF files
        elif extension == ".pdf":
            try:
                from pypdf import PdfReader
            except ImportError:
                try:
                    from PyPDF2 import PdfReader
                except ImportError:
                    return {
                        "type": "PDF",
                        "content": "PDF reading requires pypdf. Install it using: pip install pypdf"
                    }

            reader = PdfReader(io.BytesIO(file_bytes))

            pages = []

            for page_number, page in enumerate(reader.pages, start=1):
                text = page.extract_text() or ""
                pages.append(f"Page {page_number}:\n{text}")

            content = "\n\n".join(pages).strip()

            if not content:
                content = "No readable text found. This PDF may contain scanned images."

            return {
                "type": "PDF",
                "content": content
            }

        # Image files
        elif extension in [".png", ".jpg", ".jpeg"]:
            try:
                from PIL import Image
            except ImportError:
                return {
                    "type": "IMAGE",
                    "content": "Image processing requires Pillow. Install it using: pip install Pillow"
                }

            try:
                import pytesseract

                image = Image.open(io.BytesIO(file_bytes))
                extracted_text = pytesseract.image_to_string(image)

                if not extracted_text.strip():
                    extracted_text = "No readable text found in this image."

                return {
                    "type": "IMAGE",
                    "content": extracted_text
                }

            except ImportError:
                return {
                    "type": "IMAGE",
                    "content": "OCR requires pytesseract. Install it using: pip install pytesseract"
                }

            except Exception as error:
                return {
                    "type": "IMAGE",
                    "content": f"Image OCR error: {error}. Check whether Tesseract OCR is installed."
                }

        else:
            return {
                "type": "UNKNOWN",
                "content": f"Unsupported file format: {extension}"
            }

    except Exception as error:
        return {
            "type": "ERROR",
            "content": f"File processing error: {error}"
        }
