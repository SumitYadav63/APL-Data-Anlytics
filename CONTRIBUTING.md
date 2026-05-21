# Contributing to Cricket Intelligence Platform

First off, thank you for considering contributing to Cricket Intelligence Platform! 🎉

## 🌟 How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues. When creating a bug report, include:

- **Clear title and description**
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Screenshots** (if applicable)
- **Environment details** (OS, Node version, Python version)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, include:

- **Clear title and description**
- **Use case** - why is this enhancement useful?
- **Possible implementation** (if you have ideas)
- **Mockups or examples** (if applicable)

### Pull Requests

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Make your changes
4. Run tests and linting
5. Commit your changes (`git commit -m 'feat: add amazing feature'`)
6. Push to the branch (`git push origin feature/AmazingFeature`)
7. Open a Pull Request

## 📝 Commit Message Guidelines

We follow [Conventional Commits](https://www.conventionalcommits.org/):

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation only changes
- `style:` Code style changes (formatting, missing semicolons, etc)
- `refactor:` Code change that neither fixes a bug nor adds a feature
- `perf:` Performance improvements
- `test:` Adding missing tests
- `chore:` Changes to build process or auxiliary tools

**Examples:**
```
feat: add player comparison feature
fix: resolve API timeout in match insights
docs: update installation instructions
style: format code with prettier
refactor: optimize cricbuzz service
perf: improve data fetching performance
test: add unit tests for insights API
chore: update dependencies
```

## 🎨 Code Style

### Python (Backend)
- Follow [PEP 8](https://pep8.org/)
- Use [Black](https://github.com/psf/black) for formatting
- Use type hints where possible
- Write docstrings for functions and classes

```python
def get_match_insights(match_id: str) -> Dict[str, Any]:
    """
    Generate AI-powered insights for a cricket match.
    
    Args:
        match_id: Unique identifier for the match
        
    Returns:
        Dictionary containing match insights
    """
    pass
```

### TypeScript (Frontend)
- Follow [Airbnb Style Guide](https://github.com/airbnb/javascript)
- Use [Prettier](https://prettier.io/) for formatting
- Use TypeScript strict mode
- Prefer functional components with hooks

```typescript
interface MatchCardProps {
  match: Match;
  onInsightClick?: () => void;
}

export function MatchCard({ match, onInsightClick }: MatchCardProps) {
  // Component implementation
}
```

## 🧪 Testing

### Backend Tests
```bash
cd backend
pytest tests/ -v --cov=app
```

### Frontend Tests
```bash
cd frontend
npm run test
npm run test:coverage
```

### Before Submitting PR
- [ ] All tests pass
- [ ] Code is formatted
- [ ] No linting errors
- [ ] Documentation updated (if needed)
- [ ] Commit messages follow convention

## 🏗️ Development Setup

1. **Clone your fork**
   ```bash
   git clone https://github.com/YOUR_USERNAME/APL-Data-Anlytics.git
   cd APL-Data-Anlytics
   ```

2. **Add upstream remote**
   ```bash
   git remote add upstream https://github.com/SumitYadav63/APL-Data-Anlytics.git
   ```

3. **Create feature branch**
   ```bash
   git checkout -b feature/my-feature
   ```

4. **Keep your fork updated**
   ```bash
   git fetch upstream
   git merge upstream/main
   ```

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [TypeScript Handbook](https://www.typescriptlang.org/docs/)
- [Python Type Hints](https://docs.python.org/3/library/typing.html)

## 🤝 Code of Conduct

### Our Pledge

We are committed to providing a welcoming and inspiring community for all.

### Our Standards

**Positive behavior includes:**
- Using welcoming and inclusive language
- Being respectful of differing viewpoints
- Gracefully accepting constructive criticism
- Focusing on what is best for the community

**Unacceptable behavior includes:**
- Trolling, insulting/derogatory comments, and personal attacks
- Public or private harassment
- Publishing others' private information without permission
- Other conduct which could reasonably be considered inappropriate

## 💬 Questions?

Feel free to:
- Open an issue for questions
- Start a discussion in GitHub Discussions
- Reach out to maintainers

## 🎉 Recognition

Contributors will be recognized in:
- README.md Contributors section
- Release notes
- Project documentation

Thank you for contributing! 🚀
