# Contributing to SmartRoad

Thank you for your interest in contributing to the SmartRoad project! This document provides guidelines and instructions for contributing.

## 🤝 How to Contribute

### Reporting Bugs
- **Use the GitHub issue tracker** to report bugs
- Describe the issue clearly with steps to reproduce
- Include system information (OS, Python/Node version, etc.)
- Attach screenshots or error logs when relevant

### Suggesting Enhancements
- Check if the enhancement already exists in open issues
- Clearly describe the enhancement and its benefits
- Provide use cases and examples

### Submitting Code Changes
1. **Fork the repository** on GitHub
2. **Create a feature branch**:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes** with clear, descriptive commits
4. **Write or update tests** for new functionality
5. **Follow the code style** guidelines (see below)
6. **Push to your fork** and submit a Pull Request

## 📋 Code Style Guidelines

### Python Backend
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use type hints where appropriate
- Maximum line length: 100 characters
- Use 4 spaces for indentation
- Run `pylint` or `black` for formatting

Example:
```python
def detect_pothole(image_path: str) -> dict:
    """Detect potholes in the given image.
    
    Args:
        image_path: Path to the image file
        
    Returns:
        Dictionary containing detection results
    """
    # Implementation here
    pass
```

### React Frontend
- Follow [Airbnb JavaScript Style Guide](https://github.com/airbnb/javascript)
- Use functional components with hooks
- Use descriptive variable and function names
- Keep components focused and reusable
- Use camelCase for variables and functions

Example:
```jsx
const PotholeCard = ({ detection, onAnalyze }) => {
  const handleClick = () => {
    onAnalyze(detection.id);
  };

  return (
    <div className="pothole-card" onClick={handleClick}>
      {/* Component content */}
    </div>
  );
};
```

## 🔄 Git Workflow

### Commit Messages
- Use clear, descriptive commit messages
- Start with a verb (Add, Fix, Update, Remove, etc.)
- Keep first line under 72 characters
- Reference issue numbers when applicable

Examples:
```
Add pothole filtering based on area threshold
Fix depth estimation for partial masks
Update API documentation for /upload endpoint
```

### Branch Naming
- `feature/description` - for new features
- `fix/description` - for bug fixes
- `docs/description` - for documentation updates
- `refactor/description` - for code refactoring

## 🧪 Testing

### Backend Testing
```bash
cd backend
python -m pytest tests/
```

### Frontend Testing
```bash
cd frontend
npm test
```

## 📝 Documentation

- Update README.md if you add/change features
- Add docstrings to new functions
- Update API documentation for endpoint changes
- Include comments for complex logic

## ✅ Pull Request Process

1. **Update the README.md** with any new features or changes
2. **Add tests** for new functionality
3. **Ensure all tests pass**: `pytest` (backend) & `npm test` (frontend)
4. **Request review** from project maintainers
5. **Address feedback** from reviews
6. **Merge** once approved

## 📦 Development Setup

For active development:

```bash
# Backend
cd backend
python -m venv .venv
source .venv/bin/activate  # or .venv\Scripts\Activate.ps1 on Windows
pip install -r requirements/base.txt
pip install pytest black pylint

# Frontend
cd frontend
npm install
npm run dev
```

## 🐛 Known Issues

Check [GitHub Issues](https://github.com/yourrepo/SmartRoad/issues) for known issues and ongoing work.

## 📞 Questions?

- Open an issue on GitHub
- Check existing discussions
- Review the documentation in respective README files

---

**Thank you for contributing to SmartRoad!** 🎉
