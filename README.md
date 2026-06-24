# 🔀 Git Smart

> Smart git commands that save you time. AI-powered conflict resolution, auto-stash, and intelligent branching.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## ✨ Features

- 🤖 **AI Conflict Resolution** — Automatically resolve merge conflicts
- 📦 **Smart Stash** — Auto-stash when switching branches
- 🌿 **Branch Cleanup** — Delete merged branches with one command
- 📊 **Commit Statistics** — See who contributed what
- ⏪ **Undo Anything** — Safely undo any git operation
- 🔍 **Search History** — Find commits by code change

## 📦 Installation

```bash
pip install git-smart
```

## 🚀 Usage

```bash
# Smart merge with AI conflict resolution
git smart merge main

# Auto-stash and switch branch
git smart switch feature-branch

# Clean up merged branches
git smart cleanup

# Show commit statistics
git smart stats

# Undo last commit (keep changes)
git smart undo

# Find when code was added
git smart search "def calculate_price"
```

## 📖 Examples

```bash
# Instead of:
git stash
git checkout main
git pull
git checkout feature
git merge main
git stash pop

# Just do:
git smart sync
```

## 🤝 Contributing

Contributions welcome! Read [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 License

MIT © [Alan Zhang](https://github.com/zzc18429155766)
