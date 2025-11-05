# Release Guide

This document provides detailed instructions for releasing new versions of `bccr-exchange-rates` to PyPI.

## Overview

The release process is automated using GitHub Actions with PyPI's trusted publishing feature. This means:

- ✅ No need to manage PyPI tokens locally
- ✅ Secure, token-free publishing via OIDC
- ✅ Automatic building and publishing when you create a GitHub Release
- ✅ Version is managed in a single source of truth

## Prerequisites

### First-Time Setup (One-Time Only)

Before you can publish to PyPI, you need to configure PyPI's trusted publishing:

1. **Create the package on PyPI** (if not already created):
   - Go to https://pypi.org/
   - Sign in to your account
   - Click "Your projects" → "Publishing" → "Add a new pending publisher"
   - Fill in the form:
     - **PyPI Project Name**: `bccr-exchange-rates`
     - **Owner**: `jloria13` (your GitHub username/org)
     - **Repository name**: `bccr-exchange-rates`
     - **Workflow name**: `publish.yml`
     - **Environment name**: `pypi`
   - Click "Add"

2. **Configure GitHub Environment**:
   - Go to your GitHub repository settings
   - Navigate to "Environments"
   - Create a new environment named `pypi`
   - (Optional) Add protection rules like requiring reviews

3. **Set up TestPyPI** (optional, for testing):
   - Go to https://test.pypi.org/
   - Repeat the same process as above but use environment name `testpypi`

## Version Numbering

We follow [Semantic Versioning](https://semver.org/):

- **MAJOR** version (X.0.0): Incompatible API changes
- **MINOR** version (0.X.0): New functionality, backwards-compatible
- **PATCH** version (0.0.X): Bug fixes, backwards-compatible

## Release Process

### Step 1: Prepare the Release

1. **Ensure your local repository is up to date**:
   ```bash
   git checkout main
   git pull origin main
   ```

2. **Create a new branch for the release** (optional but recommended):
   ```bash
   git checkout -b release/v1.2.3
   ```

3. **Update CHANGELOG** (if you have one):
   - Document all changes since the last release
   - Organize by categories: Added, Changed, Fixed, Deprecated, Removed

### Step 2: Bump the Version

Use the provided script to bump the version automatically:

```bash
# For a patch release (1.0.0 -> 1.0.1)
python scripts/bump_version.py patch

# For a minor release (1.0.0 -> 1.1.0)
python scripts/bump_version.py minor

# For a major release (1.0.0 -> 2.0.0)
python scripts/bump_version.py major
```

The script will:
- Read the current version from `bccr_exchange_rates/__init__.py`
- Bump it according to your choice
- Update the version in the file
- Prompt you for confirmation
- Provide instructions for the next steps

### Step 3: Commit and Tag

1. **Commit the version bump**:
   ```bash
   git add bccr_exchange_rates/__init__.py
   git commit -m "Bump version to 1.2.3"
   ```

2. **Push your branch**:
   ```bash
   git push origin release/v1.2.3
   ```

3. **Create and push the tag**:
   ```bash
   git tag -a v1.2.3 -m "Release version 1.2.3"
   git push origin v1.2.3
   ```

### Step 4: Create a GitHub Release

1. Go to your repository on GitHub
2. Click "Releases" → "Draft a new release"
3. Click "Choose a tag" and select the tag you just pushed (e.g., `v1.2.3`)
4. Set the release title (e.g., `v1.2.3` or `Release 1.2.3`)
5. Add release notes describing the changes:

   ```markdown
   ## What's New

   ### Added
   - New feature X
   - New function Y

   ### Fixed
   - Bug in function Z
   - Issue with edge case

   ### Changed
   - Improved performance of X

   ## Installation

   ```bash
   pip install --upgrade bccr-exchange-rates
   ```

   **Full Changelog**: https://github.com/jloria13/bccr-exchange-rates/compare/v1.0.0...v1.2.3
   ```

6. Click "Publish release"

### Step 5: Automated Publishing

Once you publish the GitHub Release:

1. The GitHub Actions workflow will automatically trigger
2. It will:
   - Build the package
   - Run checks with `twine check`
   - Publish to PyPI using trusted publishing
3. You can monitor the progress in the "Actions" tab
4. Within a few minutes, the new version will be available on PyPI

## Testing Before Production Release

To test the release process without publishing to the production PyPI:

1. **Use the manual workflow**:
   - Go to "Actions" → "Publish to PyPI"
   - Click "Run workflow"
   - Select "testpypi" from the dropdown
   - Click "Run workflow"

2. **Install from TestPyPI to verify**:
   ```bash
   pip install --index-url https://test.pypi.org/simple/ --no-deps bccr-exchange-rates
   ```

## Troubleshooting

### Publishing Fails with "403 Forbidden"

- Ensure you've set up trusted publishing on PyPI (see Prerequisites)
- Verify the environment name matches exactly: `pypi`
- Check that the workflow name is correct: `publish.yml`

### Tag Already Exists

If you need to recreate a tag:
```bash
git tag -d v1.2.3                    # Delete locally
git push origin :refs/tags/v1.2.3   # Delete remotely
git tag -a v1.2.3 -m "Release 1.2.3" # Recreate
git push origin v1.2.3               # Push new tag
```

### Build Fails

Check the GitHub Actions logs for details. Common issues:
- Missing dependencies in `pyproject.toml`
- Syntax errors in Python files
- Import errors

### Need to Yank a Release

If you need to remove a bad release from PyPI:
1. Go to https://pypi.org/project/bccr-exchange-rates/
2. Click on the version
3. Click "Options" → "Yank"
4. Provide a reason

**Note**: Yanked releases can still be installed explicitly but won't be installed by default.

## Manual Release (Fallback)

If the automated workflow fails and you need to publish manually:

1. **Build the package**:
   ```bash
   python -m pip install --upgrade build twine
   python -m build
   ```

2. **Check the distribution**:
   ```bash
   twine check dist/*
   ```

3. **Upload to TestPyPI first** (to test):
   ```bash
   twine upload --repository testpypi dist/*
   ```

4. **Upload to PyPI**:
   ```bash
   twine upload dist/*
   ```

   You'll need a PyPI API token for manual uploads. Create one at:
   https://pypi.org/manage/account/token/

## Post-Release Checklist

- [ ] Verify the package is available on PyPI
- [ ] Test installation: `pip install --upgrade bccr-exchange-rates`
- [ ] Test that the installed version works correctly
- [ ] Update documentation if needed
- [ ] Announce the release (if applicable)
- [ ] Merge release branch back to main (if using release branches)
- [ ] Close any related GitHub issues
- [ ] Update project board/roadmap

## CI/CD Workflows

### publish.yml

Triggered by:
- Publishing a GitHub Release (automatic PyPI publish)
- Manual workflow dispatch (choose PyPI or TestPyPI)

Jobs:
1. **build**: Builds the distribution packages
2. **publish-to-pypi**: Publishes to production PyPI
3. **publish-to-testpypi**: Publishes to TestPyPI (manual only)

### ci.yml

Triggered by:
- Push to `main` or `develop` branches
- Pull requests to `main` or `develop`

Jobs:
1. **test**: Runs linting, type checking, and tests on Python 3.11 and 3.12
2. **build**: Builds the package to ensure it's buildable

## Version Management

The version is defined in **one place only**:

- **Source of truth**: `bccr_exchange_rates/__init__.py` (`__version__` variable)
- `pyproject.toml` reads it dynamically via `tool.setuptools.dynamic`
- `setup.py` reads it dynamically via regex parsing

This ensures consistency across all distribution methods.

## Resources

- [Semantic Versioning](https://semver.org/)
- [PyPI Trusted Publishing](https://docs.pypi.org/trusted-publishers/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Python Packaging Guide](https://packaging.python.org/)

## Questions?

If you encounter any issues not covered here:
1. Check the [GitHub Actions logs](https://github.com/jloria13/bccr-exchange-rates/actions)
2. Review [PyPI's trusted publishing docs](https://docs.pypi.org/trusted-publishers/)
3. Open an issue in the repository
