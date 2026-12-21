#!/usr/bin/env python3
"""生成 g6s2~g9s2 七个学期的 catalog.json（教材目录数据）。

目录来源：2026-12-19 多来源交叉核实（师梦圆 / 电子课本网 / 学科网 / 教习网），
均标注沪教版（五四制·2024 新教材）。旧版目录严禁混入。
"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent / "content" / "math" / "sh-jh-2024-54"
SOURCE_DOC = "docs/research/textbook-catalog-2024-g6-g8.md"
SOURCE_DOC_G9 = "docs/research/textbook-catalog-2024-grade9.md"

COHORTS = {
    "2026届": "六上旧教材（四年全程旧教材，考新结构卷）",
    "2027届": "六上旧教材，七至九年级新教材",
    "2028届起": "全新教材（本目录适用）",
}

# 每学期：(年级, 学期, [(章code, 章标题, [(节号, 节标题, [知识点标题...])])])
SEMESTERS = [
    (6, 2, [
        ("c1", "5 比与比例", [
            ("5.1", "比、比例及其性质", ["比的意义与性质", "比例的意义与基本性质"]),
            ("5.2", "百分数", ["百分数的意义与互化", "百分数的应用"]),
        ]),
        ("c2", "6 圆与扇形", [
            ("6.1", "圆的周长与弧长", ["圆的认识与周长", "弧长"]),
            ("6.2", "圆与扇形的面积", ["圆的面积", "扇形的面积"]),
        ]),
        ("c3", "7 可能性与统计图表", [
            ("7.1", "随机现象及其结果的可能性", ["随机现象与可能性"]),
            ("7.2", "数据的收集、整理与表达", ["数据的收集与整理", "统计图的选择"]),
            ("7.3", "百分数的统计意义", ["百分数的统计意义"]),
        ]),
        ("c4", "8 圆柱与圆锥", [
            ("8.1", "圆柱及其侧面展开图", ["圆柱的认识与表面积", "圆柱的体积"]),
            ("8.2", "圆锥及其侧面展开图", ["圆锥的认识", "圆锥的体积"]),
        ]),
        ("c5", "9 二元一次方程组", [
            ("9.1", "二元一次方程组的概念", ["二元一次方程组的概念"]),
            ("9.2", "二元一次方程组的解法", ["代入消元法", "加减消元法"]),
            ("9.3", "二元一次方程组的应用", ["二元一次方程组的应用"]),
            ("9.4", "简单的三元一次方程组", ["三元一次方程组"]),
        ]),
    ]),
    (7, 1, [
        ("c1", "10 整式的加减", [
            ("10.1", "整式", ["单项式", "多项式"]),
            ("10.2", "合并同类项", ["同类项与合并同类项"]),
            ("10.3", "整式的加法和减法", ["整式的加减"]),
        ]),
        ("c2", "11 整式的乘除", [
            ("11.1", "整式的乘法", ["同底数幂的乘法", "幂的乘方与积的乘方", "整式的乘法"]),
            ("11.2", "乘法公式", ["平方差公式", "完全平方公式"]),
            ("11.3", "整式的除法", ["同底数幂的除法", "整式的除法"]),
        ]),
        ("c3", "12 因式分解", [
            ("12.1", "因式分解的意义", ["因式分解的意义"]),
            ("12.2", "因式分解的方法", ["提公因式法", "公式法", "十字相乘法"]),
        ]),
        ("c4", "13 分式", [
            ("13.1", "分式及其性质", ["分式的概念", "分式的基本性质与约分"]),
            ("13.2", "分式的运算", ["分式的乘除", "分式的加减"]),
            ("13.3", "分式方程", ["分式方程及其解法"]),
        ]),
        ("c5", "14 图形的运动", [
            ("14.1", "平移", ["平移"]),
            ("14.2", "旋转", ["旋转"]),
            ("14.3", "轴对称", ["轴对称"]),
            ("14.4", "中心对称", ["中心对称"]),
        ]),
    ]),
    (7, 2, [
        ("c1", "15 一元一次不等式", [
            ("15.1", "不等式及其性质", ["不等式的概念与性质"]),
            ("15.2", "一元一次不等式", ["一元一次不等式的解法"]),
            ("15.3", "一元一次不等式组", ["一元一次不等式组"]),
        ]),
        ("c2", "16 相交线与平行线", [
            ("16.1", "相交线", ["对顶角与邻补角", "垂线"]),
            ("16.2", "平行线", ["平行线的判定", "平行线的性质"]),
            ("16.3", "命题与证明", ["命题、定理与证明"]),
        ]),
        ("c3", "17 三角形", [
            ("17.1", "三角形的有关概念", ["三角形的有关概念与三边关系"]),
            ("17.2", "三角形的内角和", ["三角形的内角和"]),
            ("17.3", "全等三角形及其性质", ["全等三角形及其性质"]),
            ("17.4", "三角形全等的判定", ["三角形全等的判定"]),
        ]),
        ("c4", "18 等腰三角形", [
            ("18.1", "等腰三角形的性质", ["等腰三角形的性质"]),
            ("18.2", "等腰三角形的判定", ["等腰三角形的判定"]),
            ("18.3", "等边三角形", ["等边三角形"]),
            ("18.4", "线段垂直平分线", ["线段垂直平分线"]),
        ]),
    ]),
    (8, 1, [
        ("c1", "19 实数", [
            ("19.1", "平方根与立方根", ["平方根与算术平方根", "立方根"]),
            ("19.2", "实数", ["实数的概念与运算"]),
        ]),
        ("c2", "20 二次根式", [
            ("20.1", "二次根式及其性质", ["二次根式的概念与性质"]),
            ("20.2", "二次根式的运算", ["二次根式的乘除", "二次根式的加减"]),
        ]),
        ("c3", "21 一元二次方程", [
            ("21.1", "一元二次方程的概念", ["一元二次方程的概念"]),
            ("21.2", "一元二次方程的解法", ["配方法", "公式法"]),
            ("21.3", "一元二次方程的判别式", ["根的判别式"]),
            ("21.4", "一元二次方程的根与系数的关系", ["根与系数的关系"]),
            ("21.5", "一元二次方程的应用", ["一元二次方程的应用"]),
        ]),
        ("c4", "22 直角三角形", [
            ("22.1", "直角三角形", ["直角三角形的性质"]),
            ("22.2", "角平分线", ["角平分线的性质与判定"]),
            ("22.3", "勾股定理", ["勾股定理", "勾股定理的逆定理"]),
        ]),
    ]),
    (8, 2, [
        ("c1", "23 四边形", [
            ("23.1", "多边形", ["多边形及其内角和"]),
            ("23.2", "平行四边形", ["平行四边形的性质", "平行四边形的判定"]),
            ("23.3", "矩形、菱形与正方形", ["矩形", "菱形", "正方形"]),
            ("23.4", "三角形的中位线与重心", ["三角形的中位线", "三角形的重心"]),
        ]),
        ("c2", "24 平面直角坐标系", [
            ("24.1", "平面直角坐标系", ["平面直角坐标系"]),
            ("24.2", "两点间的距离公式", ["两点间的距离公式"]),
            ("24.3", "平移与轴对称", ["坐标系中的平移与轴对称"]),
        ]),
        ("c3", "25 一次函数", [
            ("25.1", "变量与函数", ["变量与函数"]),
            ("25.2", "正比例函数", ["正比例函数"]),
            ("25.3", "一次函数", ["一次函数的图像与性质"]),
            ("25.4", "一次函数的应用", ["一次函数的应用"]),
        ]),
        ("c4", "26 反比例函数", [
            ("26.1", "反比例函数", ["反比例函数"]),
            ("26.2", "反比例函数的图像与性质", ["反比例函数的图像与性质"]),
            ("26.3", "反比例函数的应用", ["反比例函数的应用"]),
        ]),
    ]),
    (9, 1, [
        ("c1", "27 二次函数", [
            ("27.1", "二次函数的概念", ["二次函数的概念"]),
            ("27.2", "二次函数的图像与性质", ["二次函数的图像", "二次函数的性质"]),
            ("27.3", "确定二次函数的表达式", ["待定系数法求二次函数表达式"]),
            ("27.4", "二次函数与一元二次方程", ["二次函数与一元二次方程"]),
            ("27.5", "二次函数的简单应用", ["二次函数的简单应用"]),
        ]),
        ("c2", "28 相似三角形", [
            ("28.1", "成比例的线段", ["成比例的线段"]),
            ("28.2", "相似三角形", ["相似三角形的判定", "相似三角形的性质"]),
            ("28.3", "相似多边形", ["相似多边形"]),
            ("28.4", "位似多边形", ["位似多边形"]),
        ]),
        ("c3", "29 三角初步", [
            ("29.1", "锐角的正弦、余弦与正切", ["锐角三角比", "特殊角的三角比"]),
            ("29.2", "解直角三角形", ["解直角三角形", "三角比的实际应用"]),
        ]),
        ("c4", "30 投影与视图", [
            ("30.1", "投影", ["投影"]),
            ("30.2", "三视图", ["三视图"]),
            ("30.3", "立体模型的制作", ["立体模型的制作"]),
        ]),
    ]),
    (9, 2, [
        ("c1", "31 圆", [
            ("31.1", "圆的基本性质", ["圆的认识与确定", "圆心角、弧、弦与弦心距", "垂径定理"]),
            ("31.2", "直线与圆的位置关系", ["直线与圆的位置关系", "圆的切线"]),
            ("31.3", "多边形与圆", ["正多边形与圆"]),
        ]),
        ("c2", "32 抽样与数据分析", [
            ("32.1", "总体与样本", ["总体与样本"]),
            ("32.2", "数据的集中趋势", ["平均数", "中位数与众数"]),
            ("32.3", "数据的离散程度", ["方差与标准差"]),
            ("32.4", "数据的分布", ["频数分布与直方图"]),
        ]),
        ("c3", "33 随机事件的概率", [
            ("33.1", "随机事件及其发生的可能性", ["随机事件"]),
            ("33.2", "事件的概率", ["事件的概率"]),
            ("33.3", "用频率估计概率", ["用频率估计概率"]),
        ]),
    ]),
]


def slug_of(title):
    """中文标题 → 稳定英文 slug（手工映射优先）"""
    mapping = {
        "比的意义与性质": "ratio-meaning-properties",
        "比例的意义与基本性质": "proportion-basic-property",
        "百分数的意义与互化": "percent-meaning-conversion",
        "百分数的应用": "percent-applications",
        "圆的认识与周长": "circle-circumference",
        "弧长": "arc-length",
        "圆的面积": "circle-area",
        "扇形的面积": "sector-area",
        "随机现象与可能性": "random-and-probability",
        "数据的收集与整理": "data-collection",
        "统计图的选择": "chart-selection",
        "百分数的统计意义": "percent-statistics",
        "圆柱的认识与表面积": "cylinder-surface",
        "圆柱的体积": "cylinder-volume",
        "圆锥的认识": "cone-intro",
        "圆锥的体积": "cone-volume",
        "二元一次方程组的概念": "linear-system-intro",
        "代入消元法": "substitution-method",
        "加减消元法": "elimination-method",
        "二元一次方程组的应用": "linear-system-applications",
        "三元一次方程组": "three-variable-system",
        "单项式": "monomial",
        "多项式": "polynomial",
        "同类项与合并同类项": "like-terms",
        "整式的加减": "polynomial-add-sub",
        "同底数幂的乘法": "same-base-power-mult",
        "幂的乘方与积的乘方": "power-of-power",
        "整式的乘法": "polynomial-multiplication",
        "平方差公式": "difference-of-squares",
        "完全平方公式": "perfect-square",
        "同底数幂的除法": "same-base-power-div",
        "整式的除法": "polynomial-division",
        "因式分解的意义": "factorization-intro",
        "提公因式法": "common-factor",
        "公式法": "factorization-formula",
        "十字相乘法": "cross-multiplication-factor",
        "分式的概念": "fractional-expression-intro",
        "分式的基本性质与约分": "fractional-properties",
        "分式的乘除": "fractional-mult-div",
        "分式的加减": "fractional-add-sub",
        "分式方程及其解法": "fractional-equation",
        "平移": "translation",
        "旋转": "rotation",
        "轴对称": "axial-symmetry",
        "中心对称": "central-symmetry",
        "不等式的概念与性质": "inequality-properties",
        "一元一次不等式的解法": "linear-inequality",
        "一元一次不等式组": "linear-inequality-system",
        "对顶角与邻补角": "vertical-adjacent-angles",
        "垂线": "perpendicular-lines",
        "平行线的判定": "parallel-criteria",
        "平行线的性质": "parallel-properties",
        "命题、定理与证明": "theorem-and-proof",
        "三角形的有关概念与三边关系": "triangle-basics",
        "三角形的内角和": "triangle-angle-sum",
        "全等三角形及其性质": "congruent-triangles",
        "三角形全等的判定": "triangle-congruence-criteria",
        "等腰三角形的性质": "isosceles-properties",
        "等腰三角形的判定": "isosceles-criteria",
        "等边三角形": "equilateral-triangle",
        "线段垂直平分线": "perpendicular-bisector",
        "平方根与算术平方根": "square-root",
        "立方根": "cube-root",
        "实数的概念与运算": "real-numbers",
        "二次根式的概念与性质": "radical-properties",
        "二次根式的乘除": "radical-mult-div",
        "二次根式的加减": "radical-add-sub",
        "一元二次方程的概念": "quadratic-intro",
        "配方法": "completing-square",
        "公式法": "quadratic-formula",
        "因式分解法": "quadratic-factorization",
        "根的判别式": "discriminant",
        "根与系数的关系": "vieta-formulas",
        "一元二次方程的应用": "quadratic-applications",
        "直角三角形的性质": "right-triangle-properties",
        "角平分线的性质与判定": "angle-bisector",
        "勾股定理": "pythagorean-theorem",
        "勾股定理的逆定理": "pythagorean-converse",
        "多边形及其内角和": "polygon-angle-sum",
        "平行四边形的性质": "parallelogram-properties",
        "平行四边形的判定": "parallelogram-criteria",
        "矩形": "rectangle",
        "菱形": "rhombus",
        "正方形": "square",
        "三角形的中位线": "triangle-midline",
        "三角形的重心": "triangle-centroid",
        "平面直角坐标系": "coordinate-plane",
        "两点间的距离公式": "distance-formula",
        "坐标系中的平移与轴对称": "coordinate-transform",
        "变量与函数": "variables-and-functions",
        "正比例函数": "direct-proportion-function",
        "一次函数的图像与性质": "linear-function",
        "一次函数的应用": "linear-function-applications",
        "反比例函数": "inverse-proportion-function",
        "反比例函数的图像与性质": "inverse-function-properties",
        "反比例函数的应用": "inverse-function-applications",
        "二次函数的概念": "quadratic-function-intro",
        "二次函数的图像": "quadratic-function-graph",
        "二次函数的性质": "quadratic-function-properties",
        "待定系数法求二次函数表达式": "quadratic-expression",
        "二次函数与一元二次方程": "quadratic-and-equation",
        "二次函数的简单应用": "quadratic-function-applications",
        "成比例的线段": "proportional-segments",
        "相似三角形的判定": "similar-triangle-criteria",
        "相似三角形的性质": "similar-triangle-properties",
        "相似多边形": "similar-polygons",
        "位似多边形": "homothetic-polygons",
        "锐角三角比": "acute-trig-ratios",
        "特殊角的三角比": "special-angle-trig",
        "解直角三角形": "solve-right-triangle",
        "三角比的实际应用": "trig-practical-applications",
        "投影": "projection",
        "三视图": "three-views",
        "立体模型的制作": "solid-model-making",
        "圆的认识与确定": "circle-intro-grade9",
        "圆心角、弧、弦与弦心距": "central-angle-arc-chord",
        "垂径定理": "perpendicular-diameter-theorem",
        "直线与圆的位置关系": "line-circle-position",
        "圆的切线": "circle-tangent",
        "正多边形与圆": "regular-polygon-circle",
        "总体与样本": "population-sample",
        "平均数": "mean",
        "中位数与众数": "median-mode",
        "方差与标准差": "variance-standard-deviation",
        "频数分布与直方图": "frequency-histogram",
        "随机事件": "random-event",
        "事件的概率": "event-probability",
        "用频率估计概率": "frequency-estimate-probability",
    }
    if title not in mapping:
        raise ValueError(f"未映射 slug: {title}")
    return mapping[title]


def main():
    for grade, semester, chapters in SEMESTERS:
        catalog = {
            "subject": "math",
            "edition": "sh-jh-2024-54",
            "grade": grade,
            "semester": semester,
            "research_date": "2026-12-19",
            "source_doc": SOURCE_DOC_G9 if grade == 9 else SOURCE_DOC,
            "cohorts": COHORTS,
            "chapters": [],
            "version_diff": [],
            "pending_verification": [
                "节名为多来源交叉核实结果，精确用字以纸质教材为准",
                "各节课时数未列，如需排课粒度待补搜教师用书",
            ] + (["九年级下册旧教材目录为第27/28章，本目录只采用新教材第31-33章"] if grade == 9 else []),
        }
        for code, title, sections in chapters:
            sec_objs = []
            suffix = "a" if semester == 1 else "b"
            # 知识点 id 按章内全局序号累加（跨节不重置），与内容包 meta.json 的
            # kp01..kpNN 编号一致；此前按节内序号生成会导致重复引用与漏映射。
            kp_seq = 0
            for no, sec_title, kp_titles in sections:
                kp_ids = []
                for _ in kp_titles:
                    kp_seq += 1
                    kp_ids.append(f"math-sh2024-g{grade}{suffix}-{code}-kp{str(kp_seq).zfill(2)}")
                sec_objs.append({
                    "no": no,
                    "title": sec_title,
                    "kp_ids": kp_ids,
                    "_kp_titles": kp_titles,  # 临时字段，供生成脚本读取
                })
            catalog["chapters"].append({
                "code": code,
                "title": title,
                "sections": sec_objs,
            })

        # 去掉临时字段后写盘（catalog 里不保留 _kp_titles）
        clean = json.loads(json.dumps(catalog, ensure_ascii=False))
        for ch in clean["chapters"]:
            for sec in ch["sections"]:
                sec.pop("_kp_titles", None)

        out = BASE / f"g{grade}" / f"s{semester}" / "catalog.json"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps(clean, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        n_kp = sum(len(sec["kp_ids"]) for ch in clean["chapters"] for sec in ch["sections"])
        print(f"生成 {out.relative_to(BASE)}: {len(chapters)} 章 / {n_kp} 知识点")


if __name__ == "__main__":
    main()
