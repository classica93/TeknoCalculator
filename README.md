# TeknoCalculator

A modern, professional dark-themed calculator application built with Python and Tkinter. Features a sleek design, full keyboard support, and safe mathematical operations.

## Features

- ✅ Basic arithmetic: addition, subtraction, multiplication, division
- ✅ Support for decimals, percentages, brackets, and negative numbers
- ✅ Modern dark theme with professional layout
- ✅ Full keyboard input support
- ✅ Safe error handling (division by zero, invalid expressions)
- ✅ Responsive and resizable window
- ✅ Cross-platform (Windows, macOS, Linux)

## Installation & Running

### Windows

1. **Download Python** from [python.org](https://www.python.org/downloads/)
2. Extract this project or install from a distribution
3. Run `src/main.py` directly, or after installing dependencies:

```bash
pip install -r requirements.txt
python src/main.py
```

### Building Windows Executable

See the ["Build Windows EXE"](#build-windows-exe) section below.

## Usage

- Click buttons or use keyboard input
- Press `Enter` to calculate result
- Press `Esc` to clear display
- Use backspace to delete last character

## Keyboard Shortcuts

| Key | Action |
|-----|--------|
| Numbers | Enter digits |
| + - * / | Math operations |
| . | Decimal point |
| Enter | Calculate result (=) |
| Backspace | Delete last character |
| Esc | Clear display |
| Ctrl+V | Paste into display |

## Build Windows EXE

### Prerequisites

1. **Install Python 3.x** (64-bit recommended) from [python.org](https://www.python.org/downloads/windows/)
   - Make sure to check "Add Python to PATH" during installation
   
2. **Install required packages**:
   ```bash
   cd TeknoCalculator
   python -m pip install --upgrade pip
   pip install PyInstaller
   ```

3. **Build the executable**:
   ```bash
   pyinstaller --noconfirm --onefile --name="TeknoCalculator" \
       --icon=resources/calculator.ico --clean \
       src/main.py
   ```

4. **The Windows EXE will be located at**:
   ```
   dist/TeknoCalculator.exe
   ```

### GitHub Actions Workflow

This project includes a GitHub Actions workflow ([.github/workflows/build-windows.yml](.github/workflows/build-windows.yml)) that automatically builds the Windows executable on push to main branch.

**To get the finished Windows EXE:**

1. Create a GitHub repository with this project
2. Enable GitHub Actions in repository settings
3. Push code to trigger the workflow, or manually create a release
4. Once complete, download the `.exe` file from:
   - **GitHub Actions** → Recent workflows → Run build job → Artifacts
   - Or use **GitHub Releases**: [`.github/workflows/release.yml`](.github/workflows/release.yml)

### Alternative: Manual Windows Build

If you don't want to use GitHub Actions:

1. Install Python on your Windows machine
2. Open PowerShell or Command Prompt in this folder
3. Run the build command shown above
4. Copy `dist/TeknoCalculator.exe` to any location

The executable will work on Windows 10 and Windows 11 without needing Python installed.

## Project Structure

```
TeknoCalculator/
├── src/
│   ├── main.py          # Main application entry point
│   └── calculator.py    # Calculator logic module
├── resources/           # Application assets (icons, etc.)
├── tests/               # Test files
├── requirements.txt     # Python dependencies
├── README.md            # This file
├── .github/             # GitHub Actions workflows
└── PyInstaller.spec     # Optional: custom build spec
```

## License

MIT License - Feel free to use and modify.
