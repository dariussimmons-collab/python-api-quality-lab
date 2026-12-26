"""Offline example. Run python3 check_queue.py to review the synthetic queue."""
import json
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit

def review(rows):
    counts = Counter(r['id'] for r in rows)
    for row in rows:
        flags = []
        if counts[row['id']] > 1:
            flags.append('duplicate ID')
        for field in ('title', 'description', 'alt'):
            if not row.get(field, '').strip():
                flags.append('missing ' + field)
        try:
            link = urlsplit(row.get('url', ''))
            # Reading port validates numeric syntax and range, even when hostname parsed.
            _ = link.port
            if link.scheme != 'https' or not link.hostname or ' ' in link.netloc:
                flags.append('check URL format')
        except ValueError:
            flags.append('check URL format')
        yield dict(id=row['id'], title=row.get('title'), flags=flags,
                   route='repair' if flags else 'editor review')

if __name__ == '__main__':
    data = json.loads(Path(__file__).with_name('queue.json').read_text())
    print(json.dumps(list(review(data)), indent=2))
