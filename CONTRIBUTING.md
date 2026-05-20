# Contributing to DevCheck Pro

Thank you for your interest in contributing to DevCheck Pro! We welcome contributions from the community.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion:

1. Check if the issue already exists in the [issue tracker](https://github.com/yourusername/DevCheck-Pro/issues)
2. If not, create a new issue with:
   - Clear title and description
   - Steps to reproduce (for bugs)
   - Expected vs actual behavior
   - System information (OS, Python version)

### Submitting Changes

1. Fork the repository
2. Create a new branch for your feature: `git checkout -b feature/my-feature`
3. Make your changes
4. Test your changes thoroughly
5. Commit with clear messages: `git commit -m "feat: add new check for X"`
6. Push to your fork: `git push origin feature/my-feature`
7. Create a Pull Request

### Commit Message Convention

We follow the [Conventional Commits](https://www.conventionalcommits.org/) specification:

- `feat:` - New feature
- `fix:` - Bug fix
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, semicolons, etc)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Build process or auxiliary tool changes

### Code Style

- Follow PEP 8 guidelines
- Use type hints where appropriate
- Add docstrings for functions and classes
- Keep functions focused and modular

### Testing

Before submitting:

```bash
# Run the tool to ensure it works
python devcheck_pro.py

# Test on different Python versions if possible
python3.8 devcheck_pro.py
python3.9 devcheck_pro.py
python3.10 devcheck_pro.py
```

## Development Setup

```bash
# Clone your fork
git clone https://github.com/yourusername/DevCheck-Pro.git
cd DevCheck-Pro

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e .

# Run the tool
devcheck-pro
```

## Questions?

Feel free to open an issue for any questions or join our discussions.

Thank you for contributing! 🎉
