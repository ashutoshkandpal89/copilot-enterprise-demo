# GitHub Copilot — Enterprise Coding Standards

> TRAINER NOTE: This file is picked up automatically by Copilot as
> custom instructions. Show audience how you can embed org-wide
> standards so every developer gets consistent suggestions.

## Language & Style
- Python 3.10+ only. Use type hints on all function signatures.
- Follow PEP 8. Max line length: 100 characters.
- Use f-strings, not .format() or % formatting.

## Error Handling
- Never use bare `except:`. Always catch specific exceptions.
- Log errors using the `logging` module, not `print()`.
- Raise custom exceptions defined in `exceptions.py`.

## Security
- Never hardcode credentials, API keys, or secrets.
- Always validate and sanitise user inputs.
- Use parameterised queries — never string-concatenated SQL.
- Secrets must come from environment variables or a secrets manager.

## Documentation
- All public functions require a docstring (Google style).
- Include Args, Returns, and Raises sections.
- Add inline comments for non-obvious logic only.

## Testing
- Every function must have at least one unit test.
- Use pytest. Tests live in `tests/` mirroring the source structure.
- Mock all external dependencies in unit tests.
