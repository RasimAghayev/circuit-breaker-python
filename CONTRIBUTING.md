# Contributing to circuit-breaker-python

Thank you for your interest in contributing to **circuit-breaker-python**! We welcome contributions from everyone.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Setup](#development-setup)
- [Coding Standards](#coding-standards)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Issue Reporting](#issue-reporting)
- [Style Guides](#style-guides)

## Code of Conduct

This project and everyone participating in it is governed by our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

## Getting Started

1. Fork the repository
2. Clone your fork: git clone https://github.com/YOUR_USERNAME/circuit-breaker-python.git
3. Create a branch: git checkout -b feature/your-feature-name
4. Make your changes
5. Run tests and linting
6. Push to your fork and submit a Pull Request

## How to Contribute

### Reporting Bugs

Before creating a bug report, please check the [existing issues](https://github.com/RasimAghayev/circuit-breaker-python/issues) to avoid duplicates.

When creating a bug report, please include:
- Clear, descriptive title
- Steps to reproduce the issue
- Expected vs actual behavior
- Environment details (OS, version, etc.)
- Screenshots/logs if applicable

Use the [Bug Report Template](.github/ISSUE_TEMPLATE/bug.md).

### Suggesting Features

Feature requests are welcome! Please:
- Check existing issues first
- Clearly describe the feature and its use case
- Explain why this would be valuable
- Consider implementation complexity

Use the [Feature Request Template](.github/ISSUE_TEMPLATE/feature.md).

### Improving Documentation

Documentation improvements are highly valued! See [Documentation Template](.github/ISSUE_TEMPLATE/docs.md).

## Development Setup

### Prerequisites

Python 3.11+ pip pytest

### Installation

\\\ash
# Clone the repository
git clone https://github.com/RasimAghayev/circuit-breaker-python.git
cd circuit-breaker-python

python -m venv venv && source venv/bin/activate && pip install -r requirements.txt
\\\

## Coding Standards

### General Principles

- Write clean, readable, and maintainable code
- Follow the existing code style in the repository
- Add tests for new functionality
- Update documentation for API changes
- Keep commits atomic and focused

### Language-Specific Guidelines

- Follow [PEP 8](https://pep8.org/) style guide
- Use type hints where appropriate
- Maximum line length: 100 characters
- Use \lack\ for formatting, \lake8\ for linting

## Testing

- Write unit tests for all new functionality
- Aim for >80% code coverage
- Run existing tests before submitting PR
- Add integration tests for complex features

\\\ash
pytest --cov=src --cov-report=term-missing
\\\

## Pull Request Process

1. **Update documentation** for any API changes
2. **Add tests** for new functionality
3. **Ensure all tests pass** and linting is clean
4. **Update CHANGELOG.md** with your changes (under "Unreleased" section)
5. **Request review** from maintainers
6. **Address feedback** promptly
7. **Squash commits** if requested before merge

### PR Requirements

- [ ] Tests pass
- [ ] Linting passes
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] No merge conflicts
- [ ] Meaningful commit messages

## Issue Reporting

Use the appropriate issue template:
- [Bug Report](.github/ISSUE_TEMPLATE/bug.md)
- [Feature Request](.github/ISSUE_TEMPLATE/feature.md)
- [Documentation](.github/ISSUE_TEMPLATE/docs.md)

## Style Guides

### Commit Messages

Follow [Conventional Commits](https://www.conventionalcommits.org/):

\\\
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
\\\

Types: eat, ix, docs, style, efactor, 	est, chore, perf

Examples:
- eat: add new retry policy configuration
- ix: handle null pointer in circuit breaker
- docs: update installation instructions

### Branch Naming

- eature/<short-description> - New features
- ix/<short-description> - Bug fixes
- docs/<short-description> - Documentation updates
- efactor/<short-description> - Code refactoring
- 	est/<short-description> - Test additions

## Recognition

Contributors will be recognized in:
- CHANGELOG.md
- GitHub Contributors graph
- Release notes

Thank you for contributing! 🎉
