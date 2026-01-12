# Contributing Guidelines

This project follows a feature-branch workflow.

## Workflow
1. Create a feature branch from `main`
2. Implement changes with clear commits
3. Open a Pull Request (PR) to `main`
4. Ensure CI tests pass before merging

## Code Quality
- Follow PEP8 for Python code
- Add or update tests when modifying core logic
- Do not commit data or vector store files

## Testing
Run tests locally before submitting a PR:
```bash
pytest

👉 This alone **directly addresses the collaboration feedback**.

---

#### B) PR Template (OPTIONAL but very impressive)

Create:

```text
.github/pull_request_template.md
## Summary
Brief description of changes.

## Changes
- [ ] Feature
- [ ] Bug fix
- [ ] Documentation

## Testing
- [ ] Unit tests added or updated
- [ ] CI passed

## Notes
Any additional context.
