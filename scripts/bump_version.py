#!/usr/bin/env python3
"""
Version bumping script for bccr-exchange-rates.

Usage:
    python scripts/bump_version.py [major|minor|patch]

This script will:
1. Read the current version from bccr_exchange_rates/__init__.py
2. Bump the version according to the specified level
3. Update the version in __init__.py
4. Create a git tag with the new version
5. Display instructions for pushing the tag

Examples:
    python scripts/bump_version.py patch  # 1.0.0 -> 1.0.1
    python scripts/bump_version.py minor  # 1.0.0 -> 1.1.0
    python scripts/bump_version.py major  # 1.0.0 -> 2.0.0
"""

import re
import sys
from pathlib import Path
import subprocess


def get_current_version():
    """Read the current version from __init__.py."""
    init_file = Path(__file__).parent.parent / "bccr_exchange_rates" / "__init__.py"
    content = init_file.read_text()

    match = re.search(r'^__version__\s*=\s*[\'"]([^\'"]*)[\'"]', content, re.MULTILINE)
    if not match:
        raise RuntimeError("Unable to find version string in __init__.py")

    return match.group(1)


def bump_version(current_version, level):
    """Bump the version according to the specified level."""
    parts = current_version.split('.')
    if len(parts) != 3:
        raise ValueError(f"Invalid version format: {current_version}")

    major, minor, patch = map(int, parts)

    if level == 'major':
        major += 1
        minor = 0
        patch = 0
    elif level == 'minor':
        minor += 1
        patch = 0
    elif level == 'patch':
        patch += 1
    else:
        raise ValueError(f"Invalid level: {level}. Must be 'major', 'minor', or 'patch'")

    return f"{major}.{minor}.{patch}"


def update_version_in_init(new_version):
    """Update the version in __init__.py."""
    init_file = Path(__file__).parent.parent / "bccr_exchange_rates" / "__init__.py"
    content = init_file.read_text()

    new_content = re.sub(
        r'^__version__\s*=\s*[\'"][^\'"]*[\'"]',
        f'__version__ = "{new_version}"',
        content,
        flags=re.MULTILINE
    )

    init_file.write_text(new_content)
    print(f"✓ Updated version in __init__.py to {new_version}")


def create_git_tag(version):
    """Create a git tag for the new version."""
    tag_name = f"v{version}"

    try:
        # Check if there are uncommitted changes
        result = subprocess.run(
            ['git', 'status', '--porcelain'],
            capture_output=True,
            text=True,
            check=True
        )

        if result.stdout.strip():
            print("\n⚠️  Warning: You have uncommitted changes.")
            print("    Please commit the version change before creating a tag.\n")
            print("Suggested commands:")
            print(f'    git add bccr_exchange_rates/__init__.py')
            print(f'    git commit -m "Bump version to {version}"')
            print(f'    git tag -a {tag_name} -m "Release version {version}"')
            print(f'    git push origin <branch-name>')
            print(f'    git push origin {tag_name}')
            return False

        # Create annotated tag
        subprocess.run(
            ['git', 'tag', '-a', tag_name, '-m', f'Release version {version}'],
            check=True
        )
        print(f"✓ Created git tag: {tag_name}")
        print(f"\nTo push the tag and trigger the release, run:")
        print(f"    git push origin <branch-name>")
        print(f"    git push origin {tag_name}")
        return True

    except subprocess.CalledProcessError as e:
        print(f"✗ Git command failed: {e}")
        return False


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)

    level = sys.argv[1].lower()
    if level not in ['major', 'minor', 'patch']:
        print(f"Error: Invalid level '{level}'. Must be 'major', 'minor', or 'patch'")
        print(__doc__)
        sys.exit(1)

    try:
        # Get current version
        current_version = get_current_version()
        print(f"Current version: {current_version}")

        # Calculate new version
        new_version = bump_version(current_version, level)
        print(f"New version: {new_version}")

        # Confirm
        response = input(f"\nBump version from {current_version} to {new_version}? [y/N]: ")
        if response.lower() != 'y':
            print("Cancelled.")
            sys.exit(0)

        # Update version in __init__.py
        update_version_in_init(new_version)

        # Create git tag
        create_git_tag(new_version)

        print("\n✓ Version bump complete!")
        print(f"\nNext steps to publish to PyPI:")
        print("1. Commit the version change (if not already committed)")
        print("2. Push your branch and the tag to GitHub")
        print("3. Create a GitHub Release from the tag")
        print("4. The GitHub Actions workflow will automatically publish to PyPI")

    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == '__main__':
    main()
