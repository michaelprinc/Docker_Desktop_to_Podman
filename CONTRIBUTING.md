# Contributing to Docker Desktop to Podman Migration Tool

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please create an issue with:
- Clear description of the problem
- Steps to reproduce
- Expected vs actual behavior
- Your environment (OS, Python version, Docker/Podman versions)
- Any error messages or logs

### Suggesting Enhancements

For feature requests:
- Describe the enhancement clearly
- Explain why it would be useful
- Provide examples if possible

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Make your changes
4. Run tests (`python test_migration.py`)
5. Commit your changes (`git commit -m 'Add amazing feature'`)
6. Push to the branch (`git push origin feature/amazing-feature`)
7. Open a Pull Request

## 🧪 Testing

Before submitting a PR:

```bash
# Run tests
python test_migration.py

# Test with real Docker containers (if available)
python migrate_to_podman.py --identify
python migrate_to_podman.py --migrate --dry-run
```

## 📝 Code Style

- Follow PEP 8 style guide
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions focused and concise
- Add comments for complex logic

## 🌍 Internationalization

- User-facing messages should be in Czech (as per project requirements)
- Code comments and documentation can be in English
- Consider adding language support if expanding the tool

## 📋 Development Setup

```bash
# Clone the repository
git clone https://github.com/michaelprinc/Docker_Desktop_to_Podman.git
cd Docker_Desktop_to_Podman

# Verify Python installation
python --version  # Should be 3.7+

# Run tests
python test_migration.py
```

## 🎯 Areas for Contribution

Current areas that could use help:

- **Docker Compose support** - Convert docker-compose.yml files
- **Data migration** - Automated volume data transfer
- **Additional tests** - More comprehensive test coverage
- **Error handling** - Better error messages and recovery
- **Windows-specific features** - Better WSL2 integration
- **Documentation** - Additional examples and use cases
- **UI/GUI** - Optional graphical interface
- **Podman Desktop integration** - Direct integration with Podman Desktop

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## 💬 Questions?

Feel free to open an issue with your question or reach out through GitHub discussions.

Thank you for contributing! 🎉
