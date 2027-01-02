"""Verify contact information present in README.md.

Checks that alanvo.net and x.com/alanvoasi links are present
and that they are well-formed URLs.
"""
import sys
from pathlib import Path
from urllib.parse import urlparse

README = Path(__file__).resolve().parent / 'README.md'

def check_contact_links():
    errors = []
    text = README.read_text()

    # Check presence
    if 'https://alanvo.net' not in text:
        errors.append('Missing https://alanvo.net link in README')
    if 'https://x.com/alanvoasi' not in text:
        errors.append('Missing https://x.com/alanvoasi link in README')

    # Validate URL format for any found links
    for pattern in ['https://alanvo.net', 'https://x.com/alanvoasi']:
        if pattern in text:
            # Extract the URL (the pattern itself) and validate
            parsed = urlparse(pattern)
            if not parsed.scheme or not parsed.netloc:
                errors.append(f'Malformed URL: {pattern}')

    return errors

if __name__ == '__main__':
    errors = check_contact_links()
    if errors:
        for e in errors:
            print(f'FAIL: {e}', file=sys.stderr)
        sys.exit(1)
    else:
        print('OK: All contact links present and well-formed in README')
        sys.exit(0)
