# Contributing to PDF to Excel Converter

First off, thank you for considering contributing to this project! 🎉

The following is a set of guidelines for contributing to the PDF to Excel Converter. These are mostly guidelines, not rules. Use your best judgment, and feel free to propose changes to this document in a pull request.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
  - [Reporting Bugs](#reporting-bugs)
  - [Suggesting Enhancements](#suggesting-enhancements)
  - [Pull Requests](#pull-requests)
- [Development Setup](#development-setup)
- [Style Guidelines](#style-guidelines)
- [Commit Messages](#commit-messages)

## Code of Conduct

This project and everyone participating in it is governed by respect and professionalism. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check the existing issues to avoid duplicates. When you are creating a bug report, please include as many details as possible:

**Bug Report Template:**

```markdown
**Describe the bug**
A clear and concise description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '....'
3. See error

**Expected behavior**
A clear description of what you expected to happen.

**Screenshots**
If applicable, add screenshots to help explain your problem.

**Environment:**
 - OS: [e.g. Windows 10]
 - Python Version: [e.g. 3.9.7]
 - PDF Size: [e.g. 500 pages]

**Additional context**
Add any other context about the problem here.
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:

- **Use a clear and descriptive title**
- **Provide a detailed description of the suggested enhancement**
- **Explain why this enhancement would be useful**
- **List some examples of how it would be used**

### Pull Requests

1. **Fork the repository** and create your branch from `main`
   ```bash
   git checkout -b feature/AmazingFeature
   ```

2. **Make your changes**
   - Write clear, readable code
   - Add comments for complex logic
   - Update documentation if needed

3. **Test your changes**
   ```bash
   python test_extractor.py
   ```

4. **Commit your changes**
   ```bash
   git commit -m 'Add some AmazingFeature'
   ```

5. **Push to your fork**
   ```bash
   git push origin feature/AmazingFeature
   ```

6. **Open a Pull Request**
   - Provide a clear description of the changes
   - Reference any related issues
   - Include screenshots if applicable

## Development Setup

### Prerequisites

- Python 3.8 or higher
- Git
- pip

### Setup Steps

1. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/pdf-to-excel-converter-python.git
   cd pdf-to-excel-converter-python
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # Linux/Mac
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python interfaz_gui.py
   ```

5. **Run tests**
   ```bash
   python test_extractor.py
   ```

## Style Guidelines

### Python Style Guide

This project follows [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guide.

**Key Points:**

- Use 4 spaces for indentation (no tabs)
- Maximum line length: 100 characters (flexible for readability)
- Use descriptive variable names
- Add docstrings to all functions and classes
- Use type hints where appropriate

**Example:**

```python
def extraer_fecha(self, texto: str) -> str:
    """
    Extrae fecha en formato DD-MMM-YY o DD/MM/YYYY
    
    Args:
        texto (str): Texto del cual extraer la fecha
        
    Returns:
        str: Fecha formateada o cadena vacía si no se encuentra
    """
    # Implementation here
    pass
```

### Documentation

- **Code Comments**: Use comments to explain "why", not "what"
- **Docstrings**: All public functions and classes must have docstrings
- **README Updates**: Update README.md if you add new features
- **Inline Comments**: Use sparingly and only for complex logic

### Testing

- Add tests for new features
- Ensure all existing tests pass
- Test with various PDF formats and sizes
- Test edge cases (empty PDFs, corrupted files, etc.)

## Commit Messages

### Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

### Types

- **feat**: A new feature
- **fix**: A bug fix
- **docs**: Documentation only changes
- **style**: Code style changes (formatting, missing semicolons, etc.)
- **refactor**: Code refactoring without adding features or fixing bugs
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

### Examples

```bash
feat(extractor): add support for CSV export

Added ability to export extracted data to CSV format
in addition to Excel. Users can now choose output format.

Closes #42
```

```bash
fix(gui): resolve progress bar not updating

Fixed issue where progress bar would freeze when
processing large PDF files (>500 pages).

Fixes #38
```

```bash
docs(readme): update installation instructions

Added troubleshooting section for common installation
issues on Windows systems.
```

## Questions?

Feel free to open an issue with the `question` label if you have any questions about contributing!

## Recognition

Contributors will be recognized in the project README and release notes.

---

Thank you for contributing! 🚀
