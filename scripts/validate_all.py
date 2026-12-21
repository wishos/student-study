#!/usr/bin/env python3
"""全量内容校验：扫描所有学科、所有 edition 下全部学期与内容章。

用法：
    python scripts/validate_all.py
    npm run validate

只扫描 `c数字` 形式的内容章；目录清单里的 `practice` 等非内容板块不参与包校验。
学科由 content/ 下的目录自动发现（math / physics / ...），无需逐个硬编码。
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONTENT_ROOT = ROOT / "content"
VALIDATOR = ROOT / "scripts" / "validate_pack.py"


def main():
    failures = []
    total = 0

    # 自动发现 content/{subject}/{edition}/ 两级目录
    for subject_dir in sorted(d for d in CONTENT_ROOT.iterdir() if d.is_dir()):
        subject = subject_dir.name
        for edition_dir in sorted(d for d in subject_dir.iterdir() if d.is_dir()):
            edition = edition_dir.name
            for semester_dir in sorted(edition_dir.glob("g*/s*")):
                grade = int(semester_dir.parent.name[1:])
                semester = int(semester_dir.name[1:])

                for chapter_dir in sorted(semester_dir.iterdir()):
                    code = chapter_dir.name
                    if not (chapter_dir.is_dir() and code.startswith("c") and code[1:].isdigit()):
                        continue

                    total += 1
                    result = subprocess.run(
                        [
                            sys.executable,
                            str(VALIDATOR),
                            "--subject", subject,
                            "--edition", edition,
                            "--grade", str(grade),
                            "--semester", str(semester),
                            "--chapter", code,
                        ],
                        cwd=ROOT,
                        capture_output=True,
                        text=True,
                    )

                    facts = [
                        line.strip()
                        for line in result.stdout.splitlines()
                        if line.strip().startswith(("知识点节点", "疑难点", "题目"))
                    ][:3]
                    label = f"{subject}/g{grade}s{semester}/{code}"
                    ok = result.returncode == 0 and "校验通过" in result.stdout
                    print(f"{label}: {'PASS' if ok else 'FAIL'} | " + " | ".join(facts))

                    if not ok:
                        failures.append(label)
                        print(result.stdout)
                        print(result.stderr, file=sys.stderr)

    print(f"TOTAL: {total} content chapters, {len(failures)} failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
