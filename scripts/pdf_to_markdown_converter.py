#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Universal PDF to Markdown Converter
Created: 2025-08-01
Version: 1.3

Quick usage

Basic text extraction (recommended for selectable-text PDFs):
  python pdf_to_markdown_converter.py "path/to/document.pdf" "converted" \
    --engine=pdfminer --reflow --suffix reflow --md-only

Robust OCR (Windows, Poppler + Tesseract):
  python pdf_to_markdown_converter.py "path/to/document.pdf" "converted" \
    --engine=ocr --reflow --keep-pages --suffix ocr --ocr-lang eng \
    --prefer-poppler --ocr-dpi 300 --ocr-dpi-fallbacks 250,200,150 \
    --ocr-chunk-size 25 --ocr-timeout 180 --md-only

Notes
- Prefer `_ocr.md` for image-heavy PDFs; otherwise `_reflow.md`.
- Poppler path: set env POPPLER_PATH or pass --poppler-path "C:/tools/poppler/Library/bin".
- Tesseract path (optional): set env TESSERACT_PATH or pass --tesseract-path.
- If OCR fails by memory/timeouts, try lower --ocr-dpi (e.g., 200/150) or smaller --ocr-chunk-size.

Help
  python pdf_to_markdown_converter.py --help
"""

import os
import sys
import argparse
from pathlib import Path
from datetime import datetime
from typing import Tuple, List

# Lazily import engines to avoid hard dependency unless used
try:
    import PyPDF2  # type: ignore
except Exception:
    PyPDF2 = None  # type: ignore

class PDFToMarkdownConverter:
    def __init__(self):
        self.version = "1.3"
        
    def _extract_with_pypdf2(self, pdf_path: Path) -> Tuple[bool, int, str]:
        """Extract text using PyPDF2."""
        if PyPDF2 is None:
            return False, 0, "PyPDF2 not available"
        try:
            with open(pdf_path, 'rb') as pdf_file:
                pdf_reader = PyPDF2.PdfReader(pdf_file)
                text_content = []
                for page_num, page in enumerate(pdf_reader.pages, 1):
                    try:
                        page_text = page.extract_text() or ""
                        if page_text.strip():
                            text_content.append(f"\n--- Page {page_num} ---\n")
                            text_content.append(page_text)
                    except Exception as e:
                        text_content.append(f"\n--- Page {page_num} (Error: {str(e)}) ---\n")
                full_text = '\n'.join(text_content)
                return True, len(pdf_reader.pages), full_text
        except Exception as e:
            return False, 0, str(e)

    def _extract_with_pdfminer(self, pdf_path: Path) -> Tuple[bool, int, str]:
        """Extract text using pdfminer.six for better layout handling."""
        try:
            from pdfminer.high_level import extract_text
            from pdfminer.pdfpage import PDFPage
        except Exception:
            # Try to install if missing
            os.system("pip install pdfminer.six > nul 2>&1" if os.name == 'nt' else "pip install pdfminer.six > /dev/null 2>&1")
            try:
                from pdfminer.high_level import extract_text
                from pdfminer.pdfpage import PDFPage
            except Exception as e:
                return False, 0, f"pdfminer.six not available: {e}"
        try:
            text = extract_text(str(pdf_path))
            # Count pages via PDFPage
            with open(pdf_path, 'rb') as fh:
                pages = sum(1 for _ in PDFPage.get_pages(fh))
            # Insert page markers heuristically (optional). We'll not add here; reflow can handle.
            return True, pages, text
        except Exception as e:
            return False, 0, str(e)

    def _extract_with_pdfplumber(self, pdf_path: Path) -> Tuple[bool, int, str]:
        """Extract text using pdfplumber with tolerances."""
        try:
            import pdfplumber  # type: ignore
        except Exception:
            os.system("pip install pdfplumber > nul 2>&1" if os.name == 'nt' else "pip install pdfplumber > /dev/null 2>&1")
            try:
                import pdfplumber  # type: ignore
            except Exception as e:
                return False, 0, f"pdfplumber not available: {e}"
        try:
            parts = []
            with pdfplumber.open(str(pdf_path)) as pdf:
                for idx, page in enumerate(pdf.pages, 1):
                    txt = page.extract_text(x_tolerance=1.5, y_tolerance=1.0) or ""
                    if txt.strip():
                        parts.append(txt)
            return True, len(parts), "\n\n".join(parts)
        except Exception as e:
            return False, 0, str(e)

    def _detect_poppler_bin(self, provided_poppler_path: str = "") -> str:
        """Detect Poppler bin directory on Windows if not provided.

        Returns empty string if not found.
        """
        if provided_poppler_path:
            return provided_poppler_path
        env_path = os.environ.get("POPPLER_PATH", "")
        if env_path:
            return env_path
        # Common Windows locations
        candidate_dirs: List[str] = [
            "C:/Program Files/poppler/bin",
            "C:/Program Files/poppler/Library/bin",
            "C:/Program Files (x86)/poppler/bin",
            "C:/tools/poppler/bin",
        ]
        try:
            base_tools = Path("C:/tools/poppler")
            if base_tools.exists():
                for sub in base_tools.rglob("pdftoppm.exe"):
                    return str(Path(sub).parent)
        except Exception:
            pass
        for d in candidate_dirs:
            try:
                pdftoppm = Path(d) / "pdftoppm.exe"
                if pdftoppm.exists():
                    return d
            except Exception:
                continue
        return ""

    def _count_pages(self, pdf_path: Path) -> int:
        """Count number of pages in a PDF using available backends."""
        try:
            from pdfminer.pdfpage import PDFPage  # type: ignore
            with open(pdf_path, 'rb') as fh:
                return sum(1 for _ in PDFPage.get_pages(fh))
        except Exception:
            pass
        try:
            if PyPDF2 is not None:
                with open(pdf_path, 'rb') as pdf_file:
                    reader = PyPDF2.PdfReader(pdf_file)
                    return len(reader.pages)
        except Exception:
            pass
        try:
            import fitz  # type: ignore
            doc = fitz.open(str(pdf_path))
            n = doc.page_count
            doc.close()
            return n
        except Exception:
            pass
        return 0

    def convert_pdf_to_text(self, pdf_path: Path, engine: str = "pypdf2", keep_pages: bool = True) -> Tuple[bool, int, str]:
        """Convert PDF to text content using selected engine.

        engine: 'pypdf2' (default), 'pdfminer', or 'plumber'
        keep_pages: if True, insert page separators for engines that don't provide them
        """
        engine = engine.lower()
        if engine == "pdfminer":
            success, pages, text = self._extract_with_pdfminer(pdf_path)
            if success and keep_pages:
                # Add simple page markers between form feeds if any; otherwise leave as is
                # pdfminer may include form feeds; normalize them to our marker
                text = text.replace("\f", "\n\n--- Page Break ---\n\n")
            return success, pages, text
        if engine == "plumber":
            return self._extract_with_pdfplumber(pdf_path)
        # Default to PyPDF2
        return self._extract_with_pypdf2(pdf_path)

    def _ocr_with_tesseract(self, pdf_path: Path, ocr_lang: str = "eng", poppler_path: str = "", tesseract_path: str = "", dpi: int = 300,
                             dpi_fallbacks: List[int] | None = None, timeout_seconds: int = 120, chunk_size: int = 25, prefer_poppler: bool = False) -> Tuple[bool, int, str]:
        """OCR PDFs using Tesseract with robust rasterization (Poppler preferred, PyMuPDF fallback),
        DPI fallbacks, chunked processing, and timeouts to reduce memory pressure.

        - poppler_path: Explicit Poppler bin; auto-detected if empty on Windows
        - tesseract_path: Optional explicit path to tesseract binary when not on PATH
        - ocr_lang: Languages for OCR (e.g., 'eng', 'jpn', or 'eng+jpn')
        - dpi: Primary rasterization DPI
        - dpi_fallbacks: Additional DPIs to try if rasterization fails
        - timeout_seconds: Timeout for Poppler rasterization per chunk
        - chunk_size: Number of pages per rasterization chunk
        - prefer_poppler: If True, try Poppler first when available
        """
        # Import pytesseract
        try:
            import pytesseract  # type: ignore
        except Exception:
            os.system("pip install pytesseract > nul 2>&1" if os.name == 'nt' else "pip install pytesseract > /dev/null 2>&1")
            try:
                import pytesseract  # type: ignore
            except Exception as e:
                return False, 0, f"pytesseract not available: {e}"

        # Set explicit tesseract binary if provided or use common Windows default
        try:
            if tesseract_path:
                pytesseract.pytesseract.tesseract_cmd = str(Path(tesseract_path))
            elif os.name == 'nt':
                default_win_path = Path("C:/Program Files/Tesseract-OCR/tesseract.exe")
                if default_win_path.exists():
                    pytesseract.pytesseract.tesseract_cmd = str(default_win_path)
        except Exception:
            pass

        # Import pdf2image
        try:
            from pdf2image import convert_from_path  # type: ignore
        except Exception:
            os.system("pip install pdf2image > nul 2>&1" if os.name == 'nt' else "pip install pdf2image > /dev/null 2>&1")
            try:
                from pdf2image import convert_from_path  # type: ignore
            except Exception as e:
                return False, 0, f"pdf2image not available: {e}"

        # Allow environment overrides and auto-detection for Poppler
        if not poppler_path:
            poppler_path = self._detect_poppler_bin("")
        if not poppler_path:
            poppler_path = os.environ.get("POPPLER_PATH", "")
        if not tesseract_path:
            tesseract_path = os.environ.get("TESSERACT_PATH", "")

        # Prepare DPIs to try
        dpi_candidates: List[int] = [dpi]
        if dpi_fallbacks:
            for d in dpi_fallbacks:
                if isinstance(d, int) and d > 0 and d not in dpi_candidates:
                    dpi_candidates.append(d)

        # Count pages to enable chunking
        total_pages = self._count_pages(pdf_path)
        if total_pages <= 0:
            total_pages = 0  # Unknown; still attempt until a chunk fails

        # Try to load optional libs for fitz/Pillow
        fitz = None  # type: ignore
        Image = None  # type: ignore
        try:
            import fitz as _fitz  # type: ignore
            fitz = _fitz
        except Exception:
            try:
                os.system("pip install pymupdf > nul 2>&1" if os.name == 'nt' else "pip install pymupdf > /dev/null 2>&1")
                import fitz as _fitz  # type: ignore
                fitz = _fitz
            except Exception:
                fitz = None
        try:
            from PIL import Image as _Image  # type: ignore
            Image = _Image
        except Exception:
            try:
                os.system("pip install Pillow > nul 2>&1" if os.name == 'nt' else "pip install Pillow > /dev/null 2>&1")
                from PIL import Image as _Image  # type: ignore
                Image = _Image
            except Exception:
                Image = None

        # Determine engine order
        engines: List[str] = []
        if prefer_poppler and poppler_path:
            engines = ["poppler", "fitz"]
        else:
            engines = ["fitz", "poppler"] if fitz else (["poppler"] if poppler_path else [])
            if fitz and poppler_path and not engines:
                engines = ["fitz", "poppler"]
        if not engines:
            engines = ["poppler"]

        # Pre-open fitz document if needed
        fitz_doc = None
        if "fitz" in engines and fitz is not None:
            try:
                fitz_doc = fitz.open(str(pdf_path))
            except Exception:
                fitz_doc = None

        # Iterate chunks and DPIs
        page_texts: List[str] = []
        current_page_index = 1
        processed_pages = 0
        max_pages = total_pages if total_pages > 0 else 10000

        while current_page_index <= max_pages:
            start_page = current_page_index
            end_page = min(current_page_index + max(1, int(chunk_size)) - 1, max_pages)

            images = None
            last_errors: List[str] = []
            for engine_name in engines:
                for dpi_try in dpi_candidates:
                    try:
                        if engine_name == "poppler":
                            convert_kwargs = {"dpi": dpi_try, "first_page": start_page, "last_page": end_page, "timeout": timeout_seconds}
                            if poppler_path:
                                convert_kwargs["poppler_path"] = poppler_path
                            images = convert_from_path(str(pdf_path), **convert_kwargs)
                        elif engine_name == "fitz" and fitz_doc is not None and Image is not None:
                            images = []
                            zoom = dpi_try / 72.0
                            mat = fitz.Matrix(zoom, zoom)
                            for page_number in range(start_page - 1, end_page):
                                if page_number >= fitz_doc.page_count:
                                    break
                                page = fitz_doc.load_page(page_number)
                                pix = page.get_pixmap(matrix=mat, alpha=False)
                                mode = "RGB" if pix.n == 3 else "L"
                                img = Image.frombytes(mode, [pix.width, pix.height], pix.samples)
                                images.append(img)
                        else:
                            continue
                        if images is not None and len(images) > 0:
                            break
                    except Exception as e:
                        last_errors.append(f"{engine_name}@{dpi_try}: {e}")
                        images = None
                if images is not None and len(images) > 0:
                    break

            if images is None or len(images) == 0:
                if total_pages == 0:
                    break
                err_msg = "; ".join(last_errors) if last_errors else "Unknown rasterization error"
                if fitz_doc is not None:
                    try:
                        fitz_doc.close()
                    except Exception:
                        pass
                return False, processed_pages, f"Failed to rasterize pages {start_page}-{end_page}: {err_msg}"

            for local_index, img in enumerate(images, 0):
                page_number = start_page + local_index
                try:
                    txt = pytesseract.image_to_string(img, lang=ocr_lang)
                except Exception as e:
                    txt = f"[OCR error on page {page_number}: {e}]"
                page_texts.append(f"\n--- Page {page_number} ---\n\n{txt.strip()}\n")
                processed_pages += 1

            current_page_index = end_page + 1
            if total_pages == 0 and len(images) < max(1, int(chunk_size)):
                break

        if fitz_doc is not None:
            try:
                fitz_doc.close()
            except Exception:
                pass

        full_text = "\n".join(page_texts)
        return True, processed_pages if processed_pages > 0 else len(page_texts), full_text

    def _is_list_like(self, line: str) -> bool:
        stripped = line.lstrip()
        if not stripped:
            return False
        bullets = ("- ", "* ", "• ")
        if any(stripped.startswith(b) for b in bullets):
            return True
        # numbered lists like 1. 1) a) i)
        import re
        return bool(re.match(r"^(\d{1,3}[\.)]|[a-zA-Z][\.)])\s+", stripped))

    def _looks_like_heading(self, line: str) -> bool:
        if not line:
            return False
        # Short lines, few punctuation, many capitals
        if len(line) <= 80:
            letters = [c for c in line if c.isalpha()]
            if letters and sum(1 for c in letters if c.isupper()) / len(letters) >= 0.6:
                return True
            # Title Case heuristic: many words start with capital
            words = [w for w in line.split() if any(ch.isalpha() for ch in w)]
            if words:
                caps = sum(1 for w in words if w[0].isupper())
                if caps / len(words) >= 0.8:
                    return True
        return False

    def reflow_text(self, text: str, keep_page_markers: bool = False) -> str:
        """Reflow paragraph lines to improve readability.

        - Preserves blank lines, list items, and headings
        - Joins hyphenated words across line breaks
        - Collapses intra-paragraph newlines into spaces
        """
        lines = text.splitlines()
        output_lines = []
        buffer = []

        def flush_buffer():
            nonlocal buffer
            if not buffer:
                return
            paragraph = " ".join(buffer)
            # Fix hyphenation across joins: e.g., "soci- ety" -> "society"
            paragraph = paragraph.replace("- ", "-")
            paragraph = paragraph.replace("\u00ad", "")  # soft hyphen
            paragraph = paragraph.replace(" -", "-")
            output_lines.append(paragraph)
            buffer = []

        for raw in lines:
            line = raw.strip()
            if not line:
                flush_buffer()
                output_lines.append("")
                continue
            if line.startswith("--- Page ") or line == "--- Page Break ---":
                flush_buffer()
                if keep_page_markers:
                    output_lines.append("")
                    output_lines.append(line)
                    output_lines.append("")
                # If not keeping markers, just separate paragraphs
                else:
                    output_lines.append("")
                continue
            if self._is_list_like(line) or self._looks_like_heading(line):
                flush_buffer()
                output_lines.append(line)
                continue
            # Join standard paragraph lines; handle words broken by hyphen at EOL
            if line.endswith("-"):
                buffer.append(line[:-1])
            else:
                buffer.append(line)
        flush_buffer()
        # Collapse multiple blank lines to max two
        cleaned = []
        blank_count = 0
        for l in output_lines:
            if l == "":
                blank_count += 1
                if blank_count <= 2:
                    cleaned.append(l)
            else:
                blank_count = 0
                cleaned.append(l)
        return "\n".join(cleaned)

    def create_safe_filename(self, pdf_filename):
        """Create a safe filename for markdown output"""
        # Remove extension and clean up filename
        base_name = Path(pdf_filename).stem
        safe_name = "".join(c for c in base_name if c.isalnum() or c in (' ', '-', '_')).rstrip()
        safe_name = safe_name.replace(' ', '_')
        return f"{safe_name}.md"

    def create_markdown_content(self, text_content, pdf_filename, project_name=None):
        """Create formatted markdown content"""
        
        current_date = datetime.now().strftime("%Y-%m-%d")
        
        # Project tags
        project_tag = f"#project/{project_name} " if project_name else ""
        
        markdown_content = f"""# PDF Content: {pdf_filename}

{project_tag}#resource #pdf-content

---

## 📄 **Document Information**

**Original File**: `{pdf_filename}`  
**Conversion Date**: {current_date}  
**Converter Version**: {self.version}  

---

## 📝 **Content**

{text_content}

---

## 🔗 **Navigation**

- [📁 Back to Resources](../Resources/)
- [📁 Back to Project](../)

---

*This document was automatically converted from PDF format using the Universal PDF to Markdown Converter*
"""
        return markdown_content

    def convert(self, pdf_path, output_dir=None, project_name=None, engine: str = "pypdf2", reflow: bool = False, keep_pages: bool = True, suffix: str = "",
                enable_ocr_fallback: bool = False, ocr_lang: str = "eng", tesseract_path: str = "", poppler_path: str = "", ocr_dpi: int = 300,
                ocr_dpi_fallbacks: str = "", ocr_timeout: int = 120, ocr_chunk_size: int = 25, prefer_poppler: bool = False, md_only: bool = False):
        """Main conversion method"""
        
        pdf_path = Path(pdf_path)
        
        # Validate input
        if not pdf_path.exists():
            return False, f"❌ Error: PDF file not found at {pdf_path}"
        
        if not pdf_path.suffix.lower() == '.pdf':
            return False, f"❌ Error: File is not a PDF: {pdf_path}"
        
        # Set output directory
        if output_dir is None:
            output_dir = pdf_path.parent / "converted"
        else:
            output_dir = Path(output_dir)
        
        # Ensure output directory exists
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Generate output filenames
        safe_filename = self.create_safe_filename(pdf_path.name)
        if suffix:
            safe_filename = safe_filename.replace('.md', f'_{suffix}.md')
        txt_output = output_dir / safe_filename.replace('.md', '.txt')
        md_output = output_dir / safe_filename
        
        print(f"Converting PDF: {pdf_path.name}")
        print(f"Output Directory: {output_dir}")
        print(f"Text Output: {txt_output}")
        print(f"Markdown Output: {md_output}")
        
        # Convert PDF to text (or OCR)
        if engine.lower() == 'ocr':
            dpi_fallback_list: List[int] = []
            try:
                if isinstance(ocr_dpi_fallbacks, str) and ocr_dpi_fallbacks.strip():
                    dpi_fallback_list = [int(x.strip()) for x in ocr_dpi_fallbacks.split(',') if x.strip().isdigit()]
            except Exception:
                dpi_fallback_list = []
            success, pages, text_content = self._ocr_with_tesseract(
                pdf_path,
                ocr_lang=ocr_lang,
                poppler_path=poppler_path,
                tesseract_path=tesseract_path,
                dpi=ocr_dpi,
                dpi_fallbacks=dpi_fallback_list,
                timeout_seconds=ocr_timeout,
                chunk_size=ocr_chunk_size,
                prefer_poppler=prefer_poppler,
            )
        else:
            success, pages, text_content = self.convert_pdf_to_text(pdf_path, engine=engine, keep_pages=keep_pages)

        if not success:
            if enable_ocr_fallback:
                print("Primary extraction failed; attempting OCR fallback...")
                success, pages, text_content = self._ocr_with_tesseract(
                    pdf_path,
                    ocr_lang=ocr_lang,
                    poppler_path=poppler_path,
                    tesseract_path=tesseract_path,
                    dpi=ocr_dpi,
                    dpi_fallbacks=[],
                    timeout_seconds=ocr_timeout,
                    chunk_size=ocr_chunk_size,
                    prefer_poppler=prefer_poppler,
                )
            if not success:
                return False, f"❌ Error converting PDF: {text_content}"
        
        # Optionally reflow text for readability
        if reflow:
            text_content = self.reflow_text(text_content, keep_page_markers=keep_pages)

        # If text appears empty or too short, try OCR fallback (when enabled and not already OCR)
        def _looks_empty(s: str) -> bool:
            alnum = sum(ch.isalnum() for ch in s)
            return alnum < 50 or len(s.strip()) < 200

        if enable_ocr_fallback and engine.lower() != 'ocr' and _looks_empty(text_content):
            print("Text appears empty; attempting OCR fallback...")
            success, pages, text_content = self._ocr_with_tesseract(
                pdf_path,
                ocr_lang=ocr_lang,
                poppler_path=poppler_path,
                tesseract_path=tesseract_path,
                dpi=ocr_dpi,
                dpi_fallbacks=[],
                timeout_seconds=ocr_timeout,
                chunk_size=ocr_chunk_size,
                prefer_poppler=prefer_poppler,
            )
            if reflow:
                text_content = self.reflow_text(text_content, keep_page_markers=keep_pages)

        # Save text version
        try:
            if not md_only:
                with open(txt_output, 'w', encoding='utf-8') as f:
                    f.write(text_content)
        except Exception as e:
            return False, f"❌ Error saving text file: {str(e)}"
        
        # Create and save markdown version
        try:
            markdown_content = self.create_markdown_content(
                text_content, pdf_path.name, project_name
            )
            with open(md_output, 'w', encoding='utf-8') as f:
                f.write(markdown_content)
        except Exception as e:
            return False, f"❌ Error saving markdown file: {str(e)}"
        
        # Success message
        success_msg = f"""SUCCESS: PDF converted
Pages processed: {pages}
Content length: {len(text_content)} characters
Files created:
{'' if md_only else f'   - Text: {txt_output}\n'}   - Markdown: {md_output}

Preview:
{text_content[:300]}{'...' if len(text_content) > 300 else ''}
"""
        
        return True, success_msg

def main():
    parser = argparse.ArgumentParser(description='Convert PDF to Markdown format')
    parser.add_argument('pdf_path', help='Path to the PDF file')
    parser.add_argument('output_dir', nargs='?', help='Output directory (optional)')
    parser.add_argument('--project', help='Project name for tagging')
    parser.add_argument('--engine', choices=['pypdf2', 'pdfminer', 'plumber', 'ocr'], default='pdfminer', help='Text extraction engine')
    parser.add_argument('--reflow', action='store_true', help='Reflow paragraphs for readability')
    parser.add_argument('--keep-pages', action='store_true', help='Keep explicit page break markers in text')
    parser.add_argument('--suffix', default='', help='Append suffix to output filename (before extension)')
    parser.add_argument('--enable-ocr-fallback', action='store_true', help='Attempt OCR automatically if text extraction looks empty')
    parser.add_argument('--ocr-lang', default='eng', help='Tesseract languages (e.g., eng, jpn, or eng+jpn)')
    parser.add_argument('--tesseract-path', default=os.environ.get('TESSERACT_PATH', ''), help='Path to tesseract binary (optional)')
    parser.add_argument('--poppler-path', default=os.environ.get('POPPLER_PATH', ''), help='Path to Poppler bin directory (Windows)')
    parser.add_argument('--ocr-dpi', type=int, default=300, help='Rasterization DPI for OCR (higher = slower, more accurate)')
    parser.add_argument('--ocr-dpi-fallbacks', default='', help='Comma-separated fallback DPIs, e.g., "250,200,150"')
    parser.add_argument('--ocr-timeout', type=int, default=120, help='Timeout in seconds for rasterization per chunk (Poppler)')
    parser.add_argument('--ocr-chunk-size', type=int, default=25, help='Number of pages per OCR chunk to limit memory use')
    parser.add_argument('--prefer-poppler', action='store_true', help='Prefer Poppler for rasterization when available')
    parser.add_argument('--md-only', action='store_true', help='Generate only Markdown output (skip .txt)')
    parser.add_argument('--version', action='version', version=f'PDF to Markdown Converter v1.3')
    
    args = parser.parse_args()
    
    # Ensure engine dependencies are available when requested
    if args.engine == 'pypdf2' and PyPDF2 is None:
        print("Info: PyPDF2 not found. Installing...")
        os.system("pip install PyPDF2")
    elif args.engine == 'pdfminer':
        try:
            import pdfminer  # type: ignore
        except Exception:
            print("Info: pdfminer.six not found. Installing...")
            os.system("pip install pdfminer.six")
    elif args.engine == 'plumber':
        try:
            import pdfplumber  # type: ignore
        except Exception:
            print("Info: pdfplumber not found. Installing...")
            os.system("pip install pdfplumber")
    elif args.engine == 'ocr' or args.enable_ocr_fallback:
        # Prepare OCR dependencies (Python-side). System binaries still required.
        try:
            import pytesseract  # type: ignore
        except Exception:
            print("Info: pytesseract not found. Installing...")
            os.system("pip install pytesseract")
        try:
            from pdf2image import convert_from_path  # type: ignore
        except Exception:
            print("Info: pdf2image not found. Installing...")
            os.system("pip install pdf2image")
    
    # Create converter and run
    converter = PDFToMarkdownConverter()
    success, message = converter.convert(
        args.pdf_path,
        args.output_dir,
        args.project,
        engine=args.engine,
        reflow=args.reflow,
        keep_pages=args.keep_pages,
        suffix=args.suffix,
        enable_ocr_fallback=args.enable_ocr_fallback,
        ocr_lang=args.ocr_lang,
        tesseract_path=args.tesseract_path,
        poppler_path=args.poppler_path,
        ocr_dpi=args.ocr_dpi,
        ocr_dpi_fallbacks=args.ocr_dpi_fallbacks,
        ocr_timeout=args.ocr_timeout,
        ocr_chunk_size=args.ocr_chunk_size,
        prefer_poppler=args.prefer_poppler,
        md_only=args.md_only
    )
    
    print("\n" + "="*50)
    print(message)
    
    if not success:
        sys.exit(1)
    
if __name__ == "__main__":
    # If no arguments provided, show usage
    if len(sys.argv) == 1:
        print(f"""
🔧 Universal PDF to Markdown Converter v1.3

Usage Examples:
    python pdf_to_markdown_converter.py "document.pdf"
    python pdf_to_markdown_converter.py "document.pdf" "output_folder"
    python pdf_to_markdown_converter.py "document.pdf" "output_folder" --project=ProjectName
    python pdf_to_markdown_converter.py "document.pdf" --engine=pdfminer --reflow --suffix reflow --md-only
    python pdf_to_markdown_converter.py "document.pdf" --engine=ocr --ocr-dpi 300 --ocr-dpi-fallbacks 250,200,150 --ocr-chunk-size 25 --prefer-poppler --md-only

Features:
    ✅ Converts PDF to both text and markdown
    ✅ Multiple extraction engines (pdfminer recommended)
    ✅ Paragraph reflow for readability
    ✅ Handles multi-page documents
    ✅ Creates organized output structure
    ✅ Supports project tagging
    ✅ Safe filename generation
    ✅ Robust OCR with Poppler/PyMuPDF, DPI fallbacks, chunking, and timeouts
    ✅ Error handling and validation

For help: python pdf_to_markdown_converter.py --help
""")
        sys.exit(0)
    
    main()