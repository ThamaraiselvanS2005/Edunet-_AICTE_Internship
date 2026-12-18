"""Bundle the Manrope variable font for both dashboard entry points."""
from base64 import b64encode
from pathlib import Path


def manrope_css():
    fonts = Path(__file__).resolve().parent / 'fonts'
    license_text = (fonts / 'OFL.txt').read_text(encoding='utf-8')
    data = b64encode((fonts / 'Manrope.woff2').read_bytes()).decode('ascii')
    return f"""/* {license_text} */
@font-face {{
  font-family: 'Manrope';
  src: url(data:font/woff2;base64,{data}) format('woff2');
  font-style: normal;
  font-weight: 200 800;
  font-display: swap;
}}
"""
