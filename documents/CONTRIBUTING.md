# Contributing to CineMatch AI

Thank you for considering contributing to CineMatch AI! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers
- Focus on constructive feedback
- Help maintain a positive community

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](https://github.com/tahahasan01/CineMatch_Chatbot/issues)
2. Create a new issue with:
   - Clear title and description
   - Steps to reproduce
   - Expected vs actual behavior
   - Screenshots if applicable
   - Environment details (OS, Python version, etc.)

### Suggesting Features

1. Open an issue with the `enhancement` label
2. Describe the feature and its use case
3. Explain why this would be valuable
4. Provide examples if possible

### Pull Requests

1. **Fork the repository**
2. **Create a feature branch**
   ```bash
   git checkout -b feature/amazing-feature
   ```

3. **Make your changes**
   - Write clean, readable code
   - Follow existing code style
   - Add comments for complex logic
   - Update documentation if needed

4. **Test your changes**
   ```bash
   pytest tests/
   ```

5. **Commit with clear messages**
   ```bash
   git commit -m "feat: add movie filtering by rating"
   ```

6. **Push to your fork**
   ```bash
   git push origin feature/amazing-feature
   ```

7. **Open a Pull Request**
   - Describe what changed and why
   - Link related issues
   - Add screenshots for UI changes

## Development Setup

### Prerequisites
- Python 3.12+
- SQL Server (or Docker)
- Node.js 18+ (for frontend)
- Git

### Local Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/tahahasan01/CineMatch_Chatbot.git
   cd CineMatch_Chatbot
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your configuration
   ```

5. **Set up database**
   ```bash
   # Run SQL scripts in database/schema.sql
   ```

6. **Run tests**
   ```bash
   pytest
   ```

7. **Start backend**
   ```bash
   python app.py
   ```

8. **Start frontend** (in another terminal)
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

## Code Style

### Python
- Follow [PEP 8](https://pep8.org/)
- Use type hints where possible
- Maximum line length: 120 characters
- Use meaningful variable names

```python
# Good
def get_user_recommendations(user_id: int, limit: int = 10) -> List[Movie]:
    """Get personalized recommendations for user"""
    pass

# Bad
def get_recs(uid, l=10):
    pass
```

### TypeScript/React
- Use functional components with hooks
- Follow existing naming conventions
- Use TypeScript types, not `any`

```typescript
// Good
interface MovieProps {
  id: number;
  title: string;
  rating: number;
}

// Bad
interface Props {
  data: any;
}
```

## Testing

### Writing Tests
- Write tests for new features
- Aim for 70%+ code coverage
- Use descriptive test names

```python
def test_chat_endpoint_with_valid_message():
    """Test that chat endpoint returns movies for valid input"""
    response = client.post('/api/chat', json={
        'message': 'recommend action movies',
        'user_id': 1
    })
    assert response.status_code == 200
    assert 'movies' in response.json()
```

### Running Tests
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_api.py

# Run specific test
pytest tests/test_api.py::test_chat_endpoint_with_valid_message
```

## Documentation

- Update README.md if adding features
- Add docstrings to functions
- Update API_DOCUMENTATION.md for API changes
- Add comments for complex logic

```python
def calculate_hybrid_score(
    content_score: float,
    collab_score: float,
    weights: tuple[float, float]
) -> float:
    """
    Calculate weighted hybrid recommendation score
    
    Args:
        content_score: Content-based similarity score (0-1)
        collab_score: Collaborative filtering score (0-1)
        weights: Tuple of (content_weight, collab_weight)
    
    Returns:
        Combined weighted score
    
    Example:
        >>> calculate_hybrid_score(0.8, 0.6, (0.4, 0.6))
        0.68
    """
    return content_score * weights[0] + collab_score * weights[1]
```

## Commit Message Format

Follow [Conventional Commits](https://www.conventionalcommits.org/):

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Examples
```
feat(recommender): add genre boosting for personalized recs

Implements genre preference boosting based on user's liked movies.
Genres from liked movies get 2x weight, watched movies get 1x weight.

Closes #42
```

```
fix(api): handle empty movie results gracefully

Previously crashed when TMDb returned no results.
Now returns empty array with appropriate message.
```

## Pull Request Checklist

Before submitting a PR, ensure:

- [ ] Code follows project style guidelines
- [ ] All tests pass locally
- [ ] New tests added for new features
- [ ] Documentation updated
- [ ] No linting errors
- [ ] Commit messages follow format
- [ ] PR description is clear
- [ ] Related issues are linked

## Review Process

1. Maintainers review PRs within 3-5 days
2. Address feedback from reviewers
3. Once approved, PR will be merged
4. Your contribution will be credited

## Getting Help

- **Questions**: Open a GitHub Discussion
- **Bugs**: Create an Issue
- **Chat**: Join our Discord (link in README)

## Recognition

Contributors are recognized in:
- README.md contributors section
- GitHub contributors page
- Release notes

Thank you for contributing! 🎬
