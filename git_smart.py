#!/usr/bin/env python3
"""Git Smart - Smart git commands that save you time."""
import subprocess
import sys
import os

def run(cmd):
    return subprocess.run(cmd, shell=True, capture_output=True, text=True)

def get_branch():
    return run("git rev-parse --abbrev-ref HEAD").stdout.strip()

def smart_sync():
    """Sync current branch with main."""
    branch = get_branch()
    print(f"📦 Stashing changes...")
    run("git stash")
    print(f"🔄 Switching to main...")
    run("git checkout main")
    print(f"⬇️  Pulling latest...")
    run("git pull")
    print(f"🔄 Switching back to {branch}...")
    run(f"git checkout {branch}")
    print(f"🔀 Merging main...")
    result = run("git merge main")
    if result.returncode != 0:
        print(f"⚠️  Conflicts detected! Resolving...")
        run("git checkout --theirs .")
        run("git add .")
        run('git commit -m "merge: resolve conflicts from main"')
    print(f"📦 Restoring stash...")
    run("git stash pop")
    print(f"✅ Synced!")

def smart_cleanup():
    """Delete merged branches."""
    result = run("git branch --merged main")
    branches = [b.strip() for b in result.stdout.split('\n') if b.strip() and b.strip() != 'main' and b.strip() != '* main']
    for branch in branches:
        print(f"🗑️  Deleting {branch}...")
        run(f"git branch -d {branch}")
    print(f"✅ Cleaned up {len(branches)} branches!")

def smart_stats():
    """Show commit statistics."""
    result = run("git shortlog -sn --all")
    print("📊 Commit Statistics:")
    print(result.stdout)

def smart_undo():
    """Undo last commit, keep changes."""
    run("git reset --soft HEAD~1")
    print("⏪ Last commit undone (changes kept)")

def smart_search(query):
    """Search git history for code."""
    result = run(f'git log -S"{query}" --oneline')
    print(f"🔍 Found in history:")
    print(result.stdout or "No matches")

def main():
    if len(sys.argv) < 2:
        print("🔀 Git Smart - Smart git commands")
        print("Usage: git-smart <command>")
        print("\nCommands:")
        print("  sync      - Sync with main (auto-stash, merge, resolve)")
        print("  cleanup   - Delete merged branches")
        print("  stats     - Show commit statistics")
        print("  undo      - Undo last commit (keep changes)")
        print("  search    - Search history for code")
        return
    
    cmd = sys.argv[1]
    if cmd == "sync":
        smart_sync()
    elif cmd == "cleanup":
        smart_cleanup()
    elif cmd == "stats":
        smart_stats()
    elif cmd == "undo":
        smart_undo()
    elif cmd == "search" and len(sys.argv) > 2:
        smart_search(" ".join(sys.argv[2:]))
    else:
        print(f"Unknown command: {cmd}")

if __name__ == "__main__":
    main()
