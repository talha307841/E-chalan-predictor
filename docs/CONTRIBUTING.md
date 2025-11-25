# Contributing to E-Chalan

Thank you for contributing to E-Chalan! This document outlines the contribution process.

## Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Follow the project's coding standards

## Development Workflow

1. **Fork and Clone**: Fork the repository and clone your fork
2. **Create Branch**: Create a feature branch from `staging`
   ```bash
   git checkout -b feat/your-feature-name
   ```
3. **Make Changes**: Implement your changes with tests
4. **Test**: Run tests and ensure they pass
5. **Commit**: Write clear commit messages
6. **Push**: Push to your fork
7. **Pull Request**: Open a PR to `staging` with description

## Coding Standards

### Backend (Python)

- Follow PEP 8 style guide
- Use type hints
- Write docstrings for public functions
- Run `black`, `ruff`, and `mypy` before committing

### Mobile (Kotlin/Swift)

- Follow language-specific style guides
- Write unit tests for ViewModels and services
- Document public APIs

### ML (Python)

- Use Jupyter notebooks for exploration
- Convert to scripts for production
- Document feature engineering decisions

## Testing

- Write unit tests for new features
- Aim for >= 80% coverage on new code
- Include integration tests for API changes

## Pull Request Process

1. Update documentation if needed
2. Add/update tests
3. Ensure CI passes
4. Get at least one review
5. Address review feedback
6. Squash commits before merging

## Issue Reporting

Use GitHub issues with appropriate templates:
- **Feature**: Use feature template
- **Bug**: Use bug template with reproduction steps

## Questions?

Open a discussion or contact the maintainers.

