# Deprecated Files

## password_generator.py

**Status:** Deprecated  
**Reason:** Replaced by `generator.py` for better modularity and type hints

**Migration:**
- All interfaces (cli.py, gui.py, main.py) now use `generator.py`
- `password_generator.py` is kept for backward compatibility but should not be used in new code
- The new `generator.py` module provides the same functionality with improved type hints

**Action:** This file can be safely deleted in future versions.
