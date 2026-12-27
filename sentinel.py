#!/usr/bin/env python3
import re, subprocess, sys

diff = subprocess.check_output(["git", "diff", "--cached"], text=True) or subprocess.check_output(["git", "diff"], text=True)
if not diff.strip():
    print("✅ No uncommitted diff to scan.")
    sys.exit(0)

patterns = [
    (r"(gho_|ghp_|sk-[a-zA-Z0-9]{20,}|AIza[0-9A-Za-z-_]{35})", "🚨 CRITICAL: Hardcoded API Key/Token found!"),
    (r"innerHTML\s*=", "⚠️ WARNING: Unsafe innerHTML assignment detected."),
    (r"eval\(|new Function\(", "🚨 CRITICAL: Dynamic eval() execution detected.")
]
issues = [msg for rx, msg in patterns if re.search(rx, diff)]
print("\n".join(issues) if issues else "✅ PR Sentinel Audit Passed: Clean Diff!")
