# Contributing to MAMA BRIDGE

Thank you for contributing to MAMA BRIDGE!

MAMA BRIDGE is a platform designed to connect young mothers in Indigenous and local communities to educational, employment, entrepreneurship, and support opportunities.

This document explains how contributors should collaborate on the project.

## 1. Our Development Principles

All contributors should:

- Write clean, readable, and maintainable code.
- Communicate regularly about progress and challenges.
- Document important technical decisions.
- Respect user privacy and data security.
- Test changes before submitting them.
- Review each other's contributions.

## 2. Repository Structure

The repository is organised into the following main sections:

- `docs/` – Project documentation and technical designs.
- `backend/` – Backend application and API.
- `frontend/` – Frontend application.
- `README.md` – Project overview and setup information.

## 3. Branching Strategy

We will use Git branches to organise development.

| Branch | Purpose |
|---|---|
| `main` | Stable project version |
| `develop` | Integration branch for ongoing development |
| `feature/feature-name` | New features |
| `fix/issue-name` | Bug fixes |
| `docs/document-name` | Documentation changes |

Contributors should avoid making experimental changes directly to `main`.

## 4. Development Workflow

For every new feature or task:

1. Pull the latest changes from the shared repository.
2. Switch to the `develop` branch.
3. Create a new branch for the task.
4. Implement the feature or documentation change.
5. Test the changes.
6. Commit the changes using a clear commit message.
7. Push the branch to GitHub.
8. Open a Pull Request into `develop`.
9. Request a review from the other contributor.
10. Merge after the changes have been reviewed and approved.

## 5. Commit Message Convention

Commit messages should clearly describe the changes made.

Examples:

- `feat: add user registration`
- `fix: correct login validation`
- `docs: update system architecture`
- `test: add opportunity service tests`
- `refactor: improve authentication logic`

## 6. Code Quality

Contributors should:

- Use meaningful variable and function names.
- Keep functions focused on specific responsibilities.
- Avoid unnecessary code duplication.
- Handle errors appropriately.
- Add comments where logic may be difficult to understand.
- Follow the established coding style of the project.

## 7. Security Guidelines

Contributors must:

- Never commit passwords, API keys, or secret credentials.
- Use environment variables for sensitive configuration.
- Never store plain-text passwords.
- Avoid exposing private user information in logs.
- Validate and sanitise user inputs.
- Consider privacy and safeguarding throughout development.

## 8. Pull Request Guidelines

Every Pull Request should include:

- A clear title.
- A description of the changes.
- The reason for the changes.
- Relevant screenshots or test results where applicable.
- Any known limitations or issues.

Pull Requests should be reviewed before merging.

## 9. Communication and Collaboration

Both contributors are expected to:

- Agree on task responsibilities.
- Share progress and blockers.
- Discuss major architectural changes before implementation.
- Review each other's work.
- Keep documentation updated.

## 10. Final Note

MAMA BRIDGE is an evolving project. Contributors should remain open to feedback, learning, and improvements as the platform develops.

Our goal is to build a reliable, accessible, secure, and useful platform for young mothers.
