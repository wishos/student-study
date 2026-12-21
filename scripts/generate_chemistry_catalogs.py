#!/usr/bin/env python3
"""生成化学学科 g8s1/g8s2/g9s1/g9s2 的 catalog.json（沪教版上海五四制 2024 新教材）。

目录来源：docs/research/textbook-catalog-2024-chemistry.md（多来源交叉核实）。
上海五四制体系里化学自八年级起（六、七年级为科学课），教材按主题—专题—课题编排，
此处以「专题」为章（c1..）、「课题/跨学科实践」为知识点。
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "content" / "chemistry" / "sh-jh-2024-54"
SOURCE_DOC = "docs/research/textbook-catalog-2024-chemistry.md"

COHORTS = {
    "2028届起": "全新教材（本目录适用；化学自八年级起独立分科）",
}

# (年级, 学期, [(章code, 章标题, [(节号, 节标题, [知识点标题...])])])
SEMESTERS = [
    (8, 1, [
        ("c1", "专题1 化学使生活更美好", [
            ("1.1", "开启化学之门", ["开启化学之门"]),
            ("1.2", "通用的化学语言", ["通用的化学语言"]),
            ("实践", "生活垃圾的分类与回收利用", ["生活垃圾的分类与回收利用"]),
        ]),
        ("c2", "专题2 体验化学实验探究", [
            ("2.1", "走进化学实验室", ["走进化学实验室"]),
            ("2.2", "学习开展化学实验探究", ["学习开展化学实验探究"]),
            ("实践", "微型空气质量检测站的组装与使用", ["微型空气质量检测站的组装与使用"]),
        ]),
        ("c3", "专题3 空气、氧气、二氧化碳", [
            ("3.1", "空气的成分", ["空气的成分"]),
            ("3.2", "氧气和二氧化碳的性质", ["氧气和二氧化碳的性质"]),
            ("3.3", "氧气和二氧化碳的制备", ["氧气和二氧化碳的制备"]),
            ("实践", "简易供氧器的设计与制作", ["简易供氧器的设计与制作"]),
        ]),
    ]),
    (8, 2, [
        ("c1", "专题4 水", [
            ("4.1", "水的性质", ["水的性质"]),
            ("4.2", "水的自然循环与人工净化", ["水的自然循环与人工净化"]),
            ("4.3", "水的组成", ["水的组成"]),
            ("实践", "水质检测及自制净水器", ["水质检测及自制净水器"]),
        ]),
        ("c2", "专题5 物质的微观构成", [
            ("5.1", "构成物质的微观粒子", ["构成物质的微观粒子"]),
            ("5.2", "组成物质的元素", ["组成物质的元素"]),
            ("5.3", "结构多样的碳单质", ["结构多样的碳单质"]),
            ("实践", "物质组成与结构模型的制作", ["物质组成与结构模型的制作"]),
        ]),
        ("c3", "专题6 化学变化及其表示", [
            ("6.1", "化学反应中的定量关系", ["化学反应中的定量关系"]),
            ("6.2", "化学反应的表示及基本类型", ["化学反应的表示及基本类型"]),
            ("实践", "低碳行动方案设计", ["低碳行动方案设计"]),
        ]),
    ]),
    (9, 1, [
        ("c1", "专题7 溶液", [
            ("7.1", "初探溶液", ["初探溶液"]),
            ("7.2", "探究物质的溶解性", ["探究物质的溶解性"]),
            ("7.3", "学会定量表示溶液的组成", ["学会定量表示溶液的组成"]),
            ("实践", "海洋资源的综合利用与制盐", ["海洋资源的综合利用与制盐"]),
        ]),
        ("c2", "专题8 酸、碱、盐", [
            ("8.1", "初识酸和碱", ["初识酸和碱"]),
            ("8.2", "认识酸、碱、盐的性质与应用", ["认识酸、碱、盐的性质与应用"]),
            ("8.3", "调节土壤酸碱性与施用营养元素", ["调节土壤酸碱性与施用营养元素"]),
            ("实践", "探究土壤酸碱性对植物生长的影响", ["探究土壤酸碱性对植物生长的影响"]),
        ]),
    ]),
    (9, 2, [
        ("c1", "专题9 化学反应的调控", [
            ("9.1", "认识燃烧与燃料", ["认识燃烧与燃料"]),
            ("9.2", "调控燃烧的方法", ["调控燃烧的方法"]),
            ("9.3", "防止金属腐蚀的措施", ["防止金属腐蚀的措施"]),
            ("实践", "家用燃料的变迁与合理使用", ["家用燃料的变迁与合理使用"]),
        ]),
        ("c2", "专题10 化学与人类社会进步", [
            ("10.1", "化学引领新能源的开发", ["化学引领新能源的开发"]),
            ("10.2", "健康生活离不开化学", ["健康生活离不开化学"]),
            ("10.3", "化学为人类提供丰富的材料", ["化学为人类提供丰富的材料"]),
            ("实践", "航天科技中的新材料新能源", ["航天科技中的新材料新能源"]),
        ]),
    ]),
]

# 知识点标题 → slug
SLUG_MAP = {
    "开启化学之门": "chemistry-door",
    "通用的化学语言": "chemical-language",
    "生活垃圾的分类与回收利用": "waste-sorting",
    "走进化学实验室": "chemistry-lab",
    "学习开展化学实验探究": "experiment-inquiry",
    "微型空气质量检测站的组装与使用": "air-quality-station",
    "空气的成分": "air-composition",
    "氧气和二氧化碳的性质": "oxygen-co2-properties",
    "氧气和二氧化碳的制备": "oxygen-co2-preparation",
    "简易供氧器的设计与制作": "oxygen-maker",
    "水的性质": "water-properties",
    "水的自然循环与人工净化": "water-cycle-purification",
    "水的组成": "water-composition",
    "水质检测及自制净水器": "water-purifier",
    "构成物质的微观粒子": "micro-particles",
    "组成物质的元素": "elements",
    "结构多样的碳单质": "carbon-allotropes",
    "物质组成与结构模型的制作": "atom-model-making",
    "化学反应中的定量关系": "mass-conservation",
    "化学反应的表示及基本类型": "chemical-equation",
    "低碳行动方案设计": "low-carbon-plan",
    "初探溶液": "solution-intro",
    "探究物质的溶解性": "solubility",
    "学会定量表示溶液的组成": "solute-fraction",
    "海洋资源的综合利用与制盐": "salt-making",
    "初识酸和碱": "acid-base-intro",
    "认识酸、碱、盐的性质与应用": "acid-base-salt",
    "调节土壤酸碱性与施用营养元素": "soil-ph-fertilizer",
    "探究土壤酸碱性对植物生长的影响": "soil-ph-experiment",
    "认识燃烧与燃料": "combustion-fuel",
    "调控燃烧的方法": "combustion-control",
    "防止金属腐蚀的措施": "corrosion-prevention",
    "家用燃料的变迁与合理使用": "fuel-survey",
    "化学引领新能源的开发": "new-energy",
    "健康生活离不开化学": "chemistry-health",
    "化学为人类提供丰富的材料": "chemistry-materials",
    "航天科技中的新材料新能源": "space-materials",
}


def main():
    for grade, semester, chapters in SEMESTERS:
        catalog = {
            "subject": "chemistry",
            "edition": "sh-jh-2024-54",
            "grade": grade,
            "semester": semester,
            "research_date": "2026-12-21",
            "source_doc": SOURCE_DOC,
            "cohorts": COHORTS,
            "chapters": [],
            "version_diff": [
                {
                    "old": "全国版沪教版化学按第1章开启化学之门…第9章编排（章—节结构）",
                    "new": "上海五四制沪教版按主题—专题—课题编排：八上专题1-3、八下专题4-6、九上专题7-8、九下专题9-10",
                }
            ],
            "pending_verification": [
                "课题精确用字以纸质教材为准",
                "化学自八年级起独立分科，六、七年级为科学课，本学科不建 g6/g7",
            ],
        }
        for code, title, sections in chapters:
            sec_objs = []
            kp_seq = 0  # 章内全局累加序号，与实际内容包编号一致
            for no, sec_title, kp_titles in sections:
                suffix = "a" if semester == 1 else "b"
                kp_ids = []
                for _ in kp_titles:
                    kp_seq += 1
                    kp_ids.append(
                        f"chemistry-sh2024-g{grade}{suffix}-{code}-kp{str(kp_seq).zfill(2)}"
                    )
                sec_objs.append({
                    "no": no,
                    "title": sec_title,
                    "kp_ids": kp_ids,
                    "_kp_titles": kp_titles,
                })
            catalog["chapters"].append({"code": code, "title": title, "sections": sec_objs})

        clean = json.loads(json.dumps(catalog, ensure_ascii=False))
        for ch in clean["chapters"]:
            for sec in ch["sections"]:
                sec.pop("_kp_titles", None)

        out = BASE / f"g{grade}" / f"s{semester}" / "catalog.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(clean, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n_kp = sum(len(sec["kp_ids"]) for ch in clean["chapters"] for sec in ch["sections"])
        print(f"生成 {out.relative_to(BASE)}: {len(chapters)} 专题 / {n_kp} 知识点")


if __name__ == "__main__":
    main()
