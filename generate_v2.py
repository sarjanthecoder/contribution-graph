"""
GitHub Contribution Graph v2 - Natural Looking with Dark/Light Mix
Author: sarjanthecoder | Email: codecrafter2005@gmail.com

Creates varied commit counts per day for a realistic-looking graph:
  - Dark green days:   30-60 commits
  - Medium green days: 10-25 commits  
  - Light green days:  1-8 commits
  - Empty days:        0 commits (for realism)
"""

import os
import subprocess
import random
from datetime import datetime, timedelta

REPO_DIR = r"C:\Users\sarja\Downloads\contribution-graph"
USERNAME = "sarjanthecoder"
EMAIL = "codecrafter2005@gmail.com"
DAYS = 365
START_DATE = datetime(2025, 4, 2)

os.chdir(REPO_DIR)

def run_git(*args, env_extra=None):
    env = os.environ.copy()
    if env_extra:
        env.update(env_extra)
    subprocess.run(["git"] + list(args), env=env,
                   capture_output=True, text=True, encoding="utf-8")

def random_timestamp(date):
    h = random.randint(8, 23)
    m = random.randint(0, 59)
    s = random.randint(0, 59)
    return f"{date.strftime('%Y-%m-%d')} {h:02d}:{m:02d}:{s:02d}"

# ─── Weighted random commit count per day ───
# This creates a NATURAL pattern: mostly medium, some heavy, some light, few empty
def get_daily_commits():
    """Return commit count for a day using weighted distribution."""
    roll = random.random()
    if roll < 0.05:       # 5% chance: empty day
        return 0
    elif roll < 0.25:     # 20% chance: light day (1-8 commits)
        return random.randint(1, 8)
    elif roll < 0.60:     # 35% chance: medium day (10-25 commits)
        return random.randint(10, 25)
    elif roll < 0.85:     # 25% chance: heavy day (28-45 commits)
        return random.randint(28, 45)
    else:                 # 15% chance: intense day (48-60 commits)
        return random.randint(48, 60)

# ─── Commit content templates (varied for realism) ───
COMMIT_MESSAGES = [
    "feat: add new utility function",
    "fix: resolve edge case in parser",
    "refactor: improve algorithm efficiency",
    "docs: update inline documentation",
    "style: format code consistently",
    "test: add unit test coverage",
    "chore: update dependencies",
    "fix: handle null input gracefully",
    "feat: implement caching layer",
    "refactor: extract reusable module",
    "docs: add usage examples",
    "fix: correct boundary condition",
    "feat: add input validation",
    "chore: clean up unused code",
    "style: apply linter suggestions",
    "test: add integration tests",
    "feat: implement error handling",
    "refactor: simplify data flow",
    "docs: update API reference",
    "fix: resolve race condition",
    "feat: add logging support",
    "chore: configure CI pipeline",
    "refactor: modularize components",
    "test: add edge case tests",
    "fix: memory leak in handler",
    "feat: add config validation",
    "docs: write setup guide",
    "style: normalize imports",
    "feat: add retry mechanism",
    "fix: timeout handling improvement",
]

LOG_ENTRIES = [
    "Worked on algorithm optimization",
    "Fixed reported bug in data processing",
    "Added new feature module",
    "Refactored legacy code section",
    "Updated test suite with new cases",
    "Reviewed and merged pull requests",
    "Improved error handling across modules",
    "Cleaned up project structure",
    "Added documentation for new APIs",
    "Performance tuning and profiling",
    "Debugging intermittent test failures",
    "Implementing new design patterns",
    "Code review and feedback session",
    "Setting up development environment",
    "Working on database migration scripts",
    "Prototyping new UI components",
    "Fixing accessibility issues",
    "Adding internationalization support",
    "Optimizing build pipeline",
    "Security audit and fixes",
]

# ═══════════════════════════════════════════════
# MAIN EXECUTION
# ═══════════════════════════════════════════════

print("=" * 55)
print("  GitHub Contribution Graph v2 - Natural Pattern")
print("=" * 55)

# Step 1: Clean existing git history
print("\n[1/4] Cleaning up old git history...")
import shutil
git_dir = os.path.join(REPO_DIR, ".git")
if os.path.exists(git_dir):
    # Use cmd rmdir on Windows to avoid permission errors
    os.system(f'cmd /c "rmdir /s /q {git_dir}"')
    if os.path.exists(git_dir):
        try:
            shutil.rmtree(git_dir, ignore_errors=True)
        except Exception:
            pass

# Remove old files except this script
for item in os.listdir(REPO_DIR):
    full = os.path.join(REPO_DIR, item)
    if item in ("generate_v2.py", "generate_commits.py", "generate_commits.ps1"):
        continue
    if os.path.isdir(full):
        shutil.rmtree(full)
    else:
        os.remove(full)

# Step 2: Initialize fresh repo
print("[2/4] Initializing fresh repository...")
run_git("init")
run_git("config", "user.name", USERNAME)
run_git("config", "user.email", EMAIL)

# Create project files
os.makedirs("utils", exist_ok=True)
os.makedirs("algorithms", exist_ok=True)
os.makedirs("data_structures", exist_ok=True)
os.makedirs("scripts", exist_ok=True)
os.makedirs("tests", exist_ok=True)
os.makedirs("config", exist_ok=True)

with open("README.md", "w", encoding="utf-8") as f:
    f.write("# Projects Collection\n\n")
    f.write("A repository of utility scripts, algorithms, and data structures.\n\n")
    f.write("## Modules\n")
    f.write("- `utils/` - Math, string, and file helpers\n")
    f.write("- `algorithms/` - Sorting & searching\n")
    f.write("- `data_structures/` - Stack, Queue, LinkedList, BST\n")
    f.write("- `scripts/` - Standalone tools\n")
    f.write("- `tests/` - Unit tests\n")

with open(".gitignore", "w", encoding="utf-8") as f:
    f.write("__pycache__/\n*.py[cod]\n*.so\n.env\nvenv/\n*.log\n.DS_Store\n.vscode/\n.idea/\n")

with open("devlog.md", "w", encoding="utf-8") as f:
    f.write("# Development Log\n\nDaily progress tracking.\n\n")

run_git("add", ".")
ts0 = random_timestamp(START_DATE)
run_git("commit", "-m", "Initial commit: project setup", "--quiet",
        env_extra={"GIT_AUTHOR_DATE": ts0, "GIT_COMMITTER_DATE": ts0})

# Step 3: Generate commits day by day
print("[3/4] Generating commits with varied intensity...")
print("       This will take a few minutes...\n")

total_commits = 1
day_stats = {"empty": 0, "light": 0, "medium": 0, "heavy": 0, "intense": 0}

for day_offset in range(DAYS + 1):
    date = START_DATE + timedelta(days=day_offset)
    date_str = date.strftime("%Y-%m-%d")
    num_commits = get_daily_commits()

    # Track stats
    if num_commits == 0:
        day_stats["empty"] += 1
        continue
    elif num_commits <= 8:
        day_stats["light"] += 1
    elif num_commits <= 25:
        day_stats["medium"] += 1
    elif num_commits <= 45:
        day_stats["heavy"] += 1
    else:
        day_stats["intense"] += 1

    for c in range(num_commits):
        ts = random_timestamp(date)
        msg = random.choice(COMMIT_MESSAGES)
        log_entry = random.choice(LOG_ENTRIES)

        with open("devlog.md", "a", encoding="utf-8") as f:
            f.write(f"- **[{date_str}]** {log_entry}\n")

        run_git("add", "devlog.md")
        run_git("commit", "-m", msg, "--quiet",
                env_extra={"GIT_AUTHOR_DATE": ts, "GIT_COMMITTER_DATE": ts})
        total_commits += 1

    # Progress
    if day_offset % 30 == 0:
        pct = int((day_offset / DAYS) * 100)
        print(f"    {pct:3d}%  |  Day {day_offset:3d}  |  {total_commits} commits so far")

print(f"    100%  |  Day {DAYS}  |  {total_commits} total commits")

# Step 4: Summary
print("\n" + "=" * 55)
print(f"  SUCCESS! {total_commits:,} commits created")
print("=" * 55)
print(f"\n  Day distribution:")
print(f"    Empty (gray):        {day_stats['empty']:3d} days")
print(f"    Light green (1-8):   {day_stats['light']:3d} days")
print(f"    Medium green (10-25):{day_stats['medium']:3d} days")
print(f"    Dark green (28-45):  {day_stats['heavy']:3d} days")
print(f"    Intense green (48-60):{day_stats['intense']:3d} days")
print()
print("  Next steps:")
print("  1. Delete the OLD 'contribution-graph' repo on GitHub")
print("     Settings > Danger Zone > Delete this repository")
print()
print("  2. Create a NEW repo with same name: contribution-graph")
print("     https://github.com/new")
print()
print("  3. Push:")
print(f"     cd {REPO_DIR}")
print("     git branch -M main")
print(f"     git remote add origin https://github.com/{USERNAME}/contribution-graph.git")
print("     git push -u origin main")
print()
