# Contributing to Medical-O1 Fine-Tuning Project

Thank you for your interest in contributing! 🎉

This project aims to make medical AI fine-tuning accessible through Google Colab. We welcome contributions that improve documentation, code quality, performance, or add new features.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)
- [Community](#community)

## 📜 Code of Conduct

This project adheres to a Code of Conduct that all contributors are expected to follow. Please read [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) before contributing.

## 🤝 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce** the issue
- **Expected vs actual behavior**
- **Environment details** (Colab, GPU type, Python version, etc.)
- **Error messages or logs**
- **Screenshots** if applicable

**Template:**
```markdown
**Bug Description:**
[Clear description of the bug]

**To Reproduce:**
1. Step 1
2. Step 2
3. ...

**Expected Behavior:**
[What should happen]

**Actual Behavior:**
[What actually happens]

**Environment:**
- OS: [e.g., Colab, Ubuntu 20.04]
- GPU: [e.g., T4, V100]
- Python: [e.g., 3.10]
- CUDA: [e.g., 11.8]

**Additional Context:**
[Any other relevant information]
```

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. Include:

- **Clear title and description**
- **Use case** - why is this enhancement needed?
- **Proposed solution** or implementation ideas
- **Alternatives considered**
- **Additional context**

### Code Contributions

We welcome:

1. **Bug fixes**
2. **Performance improvements**
3. **Documentation improvements**
4. **New model support**
5. **New features** (discuss in an issue first)
6. **Tests and validation**

## 🛠️ Development Setup

### Prerequisites

- Python 3.8+
- Git
- (Optional) CUDA-capable GPU

### Setup Steps

1. **Fork the repository**

2. **Clone your fork**
```bash
git clone https://github.com/YOUR_USERNAME/medical-o1-sft.git
cd medical-o1-sft
```

3. **Create a virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

4. **Install dependencies**
```bash
pip install -r requirements.txt
pip install -r requirements-dev.txt  # If it exists
```

5. **Create a branch**
```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

### Running Tests

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_data_utils.py

# Run with coverage
pytest --cov=utils tests/
```

### Testing on Colab

1. Upload your modified code to Google Drive
2. Test in a Colab notebook
3. Document any Colab-specific changes

## 🔄 Pull Request Process

### Before Submitting

- [ ] Code follows the project's style guidelines
- [ ] Comments added for complex logic
- [ ] Documentation updated (if applicable)
- [ ] Tests added/updated (if applicable)
- [ ] All tests pass
- [ ] No new warnings introduced
- [ ] Commit messages are clear and descriptive

### Submitting a PR

1. **Push your changes**
```bash
git push origin feature/your-feature-name
```

2. **Create Pull Request** on GitHub

3. **Fill out the PR template** with:
   - Description of changes
   - Related issue number(s)
   - Type of change (bug fix, feature, docs, etc.)
   - Testing done
   - Screenshots (if UI changes)

4. **Wait for review** - maintainers will review your PR

5. **Address feedback** - make requested changes if needed

6. **Merge** - once approved, your PR will be merged!

### PR Title Format

Use conventional commits format:

```
<type>(<scope>): <short summary>

Examples:
feat(training): add support for Llama-3 models
fix(data): handle empty dataset edge case
docs(readme): update installation instructions
perf(qlora): optimize memory usage in training loop
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style (formatting, etc.)
- `refactor`: Code refactoring
- `perf`: Performance improvement
- `test`: Adding tests
- `chore`: Maintenance tasks

## 📝 Style Guidelines

### Python Code Style

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use meaningful variable names
- Maximum line length: 100 characters
- Use type hints where appropriate
- Add docstrings for functions and classes

**Example:**
```python
def load_medical_dataset(
    dataset_name: str,
    max_samples: Optional[int] = None,
    cache_dir: Optional[str] = None
) -> Dataset:
    """
    Load the medical-o1-reasoning-SFT dataset.
    
    Args:
        dataset_name: Name of the dataset on HuggingFace
        max_samples: Maximum number of samples to load (None = all)
        cache_dir: Directory to cache the dataset
    
    Returns:
        Loaded dataset
    
    Raises:
        ValueError: If dataset_name is invalid
    """
    # Implementation
    pass
```

### Documentation

- Use clear, concise language
- Include code examples
- Update README.md for significant changes
- Add comments for complex logic
- Keep existing documentation style

### Commit Messages

- Use present tense ("Add feature" not "Added feature")
- Use imperative mood ("Move cursor to..." not "Moves cursor to...")
- Reference issues and PRs when relevant
- Keep first line under 72 characters

**Good examples:**
```
feat(training): add gradient accumulation support

fix(data): handle None values in dataset preprocessing (#123)

docs(quickstart): clarify GPU activation steps

refactor(model): extract LoRA config to separate function
```

## 🧪 Testing Guidelines

### Writing Tests

- Place tests in `tests/` directory
- Mirror the structure of the main codebase
- Use descriptive test names
- Test edge cases and error conditions

**Example:**
```python
def test_load_dataset_with_max_samples():
    """Test that max_samples parameter limits dataset size."""
    dataset = load_medical_dataset(
        "FreedomIntelligence/medical-o1-reasoning-SFT",
        max_samples=100
    )
    assert len(dataset) == 100

def test_load_dataset_invalid_name():
    """Test that invalid dataset name raises ValueError."""
    with pytest.raises(ValueError):
        load_medical_dataset("invalid/dataset/name")
```

## 🎨 Areas for Contribution

### High Priority

- [ ] Add comprehensive unit tests
- [ ] Improve error handling and logging
- [ ] Add support for more model architectures
- [ ] Optimize memory usage
- [ ] Better documentation with examples

### Medium Priority

- [ ] Add evaluation metrics (BLEU, ROUGE, etc.)
- [ ] Support for multi-GPU training
- [ ] Add data augmentation techniques
- [ ] Create benchmark suite
- [ ] Add visualization tools

### Good First Issues

Look for issues labeled `good first issue` - these are suitable for newcomers!

## 🌍 Community

### Communication Channels

- **GitHub Issues**: Bug reports, feature requests
- **GitHub Discussions**: Q&A, ideas, general discussion
- **Pull Requests**: Code contributions

### Getting Help

- Check existing issues and discussions
- Read the documentation thoroughly
- Ask clear, specific questions
- Provide context and examples

## 🙏 Recognition

Contributors will be:
- Listed in the README.md Contributors section
- Mentioned in release notes (for significant contributions)
- Given credit in their PR descriptions

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## ❓ Questions?

Feel free to:
- Open an issue with the `question` label
- Start a discussion in GitHub Discussions
- Reach out to maintainers

---

**Thank you for contributing to making medical AI more accessible! 🏥🤖**
