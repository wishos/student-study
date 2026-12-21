#!/usr/bin/env python3
"""数学内容审计：难度分布合理性 + 内容缺失检查（只读，不改任何内容）。

用法：python scripts/audit_math.py
输出：按年级/学期的难度统计、难度倒挂线索、目录覆盖缺口、stub 清单。
"""
import json
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = ROOT / "content" / "math" / "sh-jh-2024-54"


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def semester_label(g, s):
    cn = {6: "六", 7: "七", 8: "八", 9: "九"}
    return f"{cn.get(g, g)}{'上' if s == 1 else '下'}"


def main():
    # 1. 收集所有 meta
    kps = []
    for meta in sorted(BASE.glob("g*/s*/c[0-9]*/**/meta.json")):
        kps.append(load_json(meta))

    by_sem = defaultdict(list)
    for k in kps:
        by_sem[(k["grade"], k["semester"])].append(k)

    print("=" * 72)
    print("数学内容审计 · 沪教版五四制 2024 · 六至九年级")
    print("=" * 72)
    print(f"知识点总数：{len(kps)}")
    statuses = Counter(k.get("status", "complete") for k in kps)
    print(f"状态分布：{dict(statuses)}")

    # 2. 难度分布（全局 + 分学期）
    print("\n【一、难度分布】")
    all_diff = Counter(k["difficulty"] for k in kps)
    print("全局难度分布：" + "  ".join(f"{d}级:{all_diff.get(d,0)}" for d in range(1, 6)))

    print("\n各学期难度分布与均值：")
    sem_avg = {}
    for (g, s), items in sorted(by_sem.items()):
        dc = Counter(k["difficulty"] for k in items)
        avg = sum(k["difficulty"] for k in items) / len(items)
        sem_avg[(g, s)] = avg
        bar = " ".join(f"{d}:{dc.get(d,0)}" for d in range(1, 6))
        print(f"  {semester_label(g,s)}(g{g}s{s}) n={len(items):2d} 均值={avg:.2f}  [{bar}]")

    # 3. 难度随年级递进检查（跨学期均值序列）
    print("\n【二、难度递进检查】")
    seq = [(semester_label(g, s), sem_avg[(g, s)]) for (g, s) in sorted(sem_avg)]
    print("学期均值序列：" + " → ".join(f"{lab} {v:.2f}" for lab, v in seq))
    drops = []
    for i in range(1, len(seq)):
        prev, cur = seq[i - 1], seq[i]
        if cur[1] < prev[1] - 0.15:
            drops.append(f"{prev[0]}({prev[1]:.2f}) → {cur[0]}({cur[1]:.2f}) 下降 {prev[1]-cur[1]:.2f}")
    if drops:
        print("均值下降的学期衔接（需人工判断是否合理）：")
        for d in drops:
            print("  - " + d)
    else:
        print("未发现明显的学期均值回落。")

    # 4. 认知层级分布
    print("\n【三、认知层级分布】")
    cog = Counter(k.get("cognitive_level", "?") for k in kps)
    print("  " + "  ".join(f"{k}:{v}" for k, v in cog.most_common()))

    # 5. 目录覆盖检查
    print("\n【四、目录覆盖检查（对照 catalog.json）】")
    meta_ids = {k["id"] for k in kps}
    stub_ids = {k["id"] for k in kps if k.get("status") == "stub"}
    grand_total_sections = 0
    empty_sections = []
    dangling_ids = []
    catalog_only = []
    for cat in sorted(BASE.glob("g*/s*/catalog.json")):
        data = load_json(cat)
        g, s = data["grade"], data["semester"]
        for ch in data["chapters"]:
            for sec in ch["sections"]:
                grand_total_sections += 1
                ids = sec.get("kp_ids", [])
                label = f"{semester_label(g,s)} {sec.get('no','')} {sec['title']}"
                if not ids:
                    empty_sections.append(label)
                for kid in ids:
                    if kid not in meta_ids:
                        dangling_ids.append(f"{label} → {kid}（无对应 meta）")
    # catalog 中被引用但空的 kp_ids 已统计；反向：meta 未被任何 catalog 引用
    referenced = set()
    for cat in BASE.glob("g*/s*/catalog.json"):
        data = load_json(cat)
        for ch in data["chapters"]:
            for sec in ch["sections"]:
                referenced.update(sec.get("kp_ids", []))
    for kid in sorted(meta_ids - referenced):
        catalog_only.append(kid)

    print(f"目录小节总数：{grand_total_sections}")
    print(f"  空小节（kp_ids 为空，多为综合与实践）：{len(empty_sections)}")
    for x in empty_sections:
        print("    · " + x)
    print(f"  目录引用但不存在的知识点 ID：{len(dangling_ids)}")
    for x in dangling_ids:
        print("    · " + x)
    print(f"  有 meta 但未出现在任何目录小节的知识点：{len(catalog_only)}")
    for x in catalog_only:
        print("    · " + x)

    # 6. stub 清单
    print("\n【五、占位（stub）知识点清单】")
    if stub_ids:
        for k in sorted(kps, key=lambda x: x["id"]):
            if k.get("status") == "stub":
                print(f"  · {k['id']}  {k['title']}  (难度{k['difficulty']})")
    else:
        print("  无 stub，全部为完整内容包。")

    # 7. 前置依赖合法性
    print("\n【六、前置依赖引用检查】")
    bad_pre = []
    for k in kps:
        for pid in k.get("prerequisites", []):
            if pid not in meta_ids:
                bad_pre.append(f"{k['id']} 的前置 {pid} 不存在")
    if bad_pre:
        for x in bad_pre:
            print("  · " + x)
    else:
        print("  全部前置依赖均可解析。")

    # 8. 每章难度极值与异常点（单学期内最大跨度）
    print("\n【七、各学期内难度极值】")
    for (g, s), items in sorted(by_sem.items()):
        lo = min(items, key=lambda k: k["difficulty"])
        hi = max(items, key=lambda k: k["difficulty"])
        print(f"  {semester_label(g,s)}: 最低 [{lo['difficulty']}] {lo['title']} ｜ 最高 [{hi['difficulty']}] {hi['title']}")


if __name__ == "__main__":
    main()
