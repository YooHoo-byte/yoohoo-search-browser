# Yoohoo Browser Pro

A professional-grade, native web browser built with **Python 3**, **PySide6**, and **QtWebEngine**. This browser features a premium monochrome design and is fully modularized for high maintainability.

## Project Structure (35+ files)

- **main.py**: The entry point for the browser.
- **app/core/**: Core engine and database management (SQLite).
- **app/ui/**: All UI components (Tabs, Toolbars, Sidebars, Dialogs).
- **app/services/**: Dedicated services for History, Bookmarks, and Settings.
- **app/utils/**: Shared constants, icons, and helper functions.
- **tests/**: Automated unit tests for core services.

## Key Features

- **Modern Web Engine**: Powered by QtWebEngine for state-of-the-art rendering.
- **Advanced Multi-Tab System**: Custom tab management with state persistence.
- **Intelligent Address Bar**: Context-aware suggestions based on activity.
- **Persistent Management**: Dedicated database layer for bookmarks and browsing history.
- **Premium Aesthetics**: Curated monochrome QSS theme with smooth interactions.

## How to Run

Ensure you have `PySide6` installed (available in the system `python3` environment):

```bash
python3 main.py
```

## Shortcuts

- **Ctrl + T**: New Tab
- **Ctrl + W**: Close Tab
- **Ctrl + L**: Focus Address Bar
- **Ctrl + R**: Reload Current Page
