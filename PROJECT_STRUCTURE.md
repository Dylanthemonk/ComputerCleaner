# Computer Cleaner - Final Project Structure

## Project Root
- `README.md` - Project documentation and setup instructions
- `SUMMARY.md` - Project summary and technical overview
- `main.py` - Main entry point for the GUI application
- `text_mode.py` - Text-based version for environments without GUI
- `requirements.txt` - Python dependencies
- `setup.sh` - Automated setup script (Linux/macOS)
- `setup.bat` - Automated setup script (Windows)
- `run.bat` - Run script (Windows)
- `test_components.py` - Component testing script

## Source Code (`src/`)
- `__init__.py` - Package initialization
- `app.py` - Main application class

### GUI Components (`src/gui/`)
- `__init__.py` - Package initialization
- `login_screen.py` - Login interface
- `main_screen.py` - Main application interface
- `process_view.py` - Detailed process view

### System Components (`src/system/`)
- `__init__.py` - Package initialization
- `scanner.py` - System process scanning (requires psutil)
- `mock_scanner.py` - Mock scanner for demonstration
- `process_manager.py` - Process management functionality

### Utilities (`src/utils/`)
- `__init__.py` - Package initialization
- `categorizer.py` - Application categorization logic

## Key Features Implemented
1. ✅ Login screen with authentication
2. ✅ Main interface with "Scan & Clean" button
3. ✅ System scanning for running applications
4. ✅ Application categorization (Browsers, Communication Apps, etc.)
5. ✅ Interactive UI for expanding categories
6. ✅ Detailed process view for applications
7. ✅ Granular process/tab management
8. ✅ Full application shutdown
9. ✅ Non-destructive process closing (no uninstallation)
10. ✅ Graceful fallback when dependencies are missing
11. ✅ Cross-platform compatibility

## Technology Stack
- Python 3.x
- Tkinter (GUI)
- psutil (system utilities)
- Modular architecture

## Usage
1. Run `./setup.sh` to install dependencies (Linux/macOS)
   Or run `setup.bat` (Windows)
2. Start GUI version: `python3 main.py` (Linux/macOS) or `python main.py` (Windows)
   Or run `run.bat` (Windows)
3. Start text version: `python3 text_mode.py` (Linux/macOS) or `python text_mode.py` (Windows) (when GUI not available)

## Testing
- Run `python3 test_components.py` to test individual components