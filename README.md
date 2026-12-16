# atlas-observatory-146 — Alan Vo

Current version: `1.1.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


## Overview

This repository is part of the Alan portfolio worker on MX26. It implements one bounded checkpoint: a small source-code change + targeted test demonstrating the checkpoint pattern from the checkpoint_scope module.

## Checkpoint Demo

The `checkpoint_demo.py` module provides `next_demo_slice()` which selects the smallest useful part of an unfinished acceptance item, following the pattern from `checkpoint_scope.next_slice`.

### Usage

```python
from checkpoint_demo import next_demo_slice
result = next_demo_slice(pathlib.Path('/path/to/repo'))
```

## Test

Run the targeted test:
```bash
python3 -m unittest test_checkpoint_demo -v
```

## Contact

- **Website**: https://alanvo.net
- **X (Twitter)**: https://x.com/alanvoasi

## License

MIT License - see LICENSE file for details.

Maintainer: Alan Vo <alanvo@gmail.com>
