"""Verify contact information present in README.md.

Checks that alanvo.net and x.com/alanvoasi links are present.
"""
import sys
from pathlib import Path

README = Path(__file__).resolve().parent / 'README.md'

def check_contact_links():
    errors = []
    text = README.read_text()
    if 'https://alanvo.net' not in text:
        errors.append('Missing https://alanvo.net link in README')
    if 'https://x.com/alanvoasi' not in text:
        errors.append('Missing https://x.com/alanvoasi link in README')
    return errors

if __name__ == '__main__':
    errors = check_contact_links()
    if errors:
        for e in errors:
            print(f'FAIL: {e}', file=sys.stderr)
        sys.exit(1)
    else:
        print('OK: All contact links present in README')
        sys.exit(0)
