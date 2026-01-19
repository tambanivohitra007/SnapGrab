# SnapGrab Contribution Guide

Thank you for your interest in contributing to SnapGrab! This guide will help you get started.

## Getting Started

1. **Fork the repository**
2. **Clone your fork**: `git clone <your-fork-url>`
3. **Create a branch**: `git checkout -b feature/your-feature-name`
4. **Make changes** and test thoroughly
5. **Commit**: `git commit -am "Add: description of your changes"`
6. **Push**: `git push origin feature/your-feature-name`
7. **Create a Pull Request**

## Development Setup

```bash
# Install dependencies
pip install -r requirements.txt

# Install development dependencies
pip install pytest pytest-cov black flake8

# Run tests
pytest

# Format code
black snapgrab.py snapgrab_utils.py

# Check code style
flake8 snapgrab.py snapgrab_utils.py
```

## Code Standards

- Follow PEP 8 style guide
- Add docstrings to functions and classes
- Write tests for new features
- Keep commits atomic and well-documented

## Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=snapgrab

# Run specific test
pytest test_snapgrab.py::TestURLValidator
```

## Issues

When creating an issue, please include:
- Clear description of the problem
- Steps to reproduce (if applicable)
- Expected vs actual behavior
- Your environment (OS, Python version, etc.)
- Error messages or logs

## Pull Requests

- Keep PRs focused on a single feature or fix
- Include tests for your changes
- Update documentation if needed
- Reference related issues

## Areas for Contribution

- **Features**: Resolution selection, batch downloads, schedule downloads
- **Quality**: Bug fixes, performance improvements
- **Documentation**: Examples, troubleshooting guides
- **Testing**: Unit tests, integration tests

## Questions?

Feel free to open an issue with the `question` label or reach out to the maintainers.

Thanks for contributing! 🎉
