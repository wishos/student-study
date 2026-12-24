/**
 * 全站统一数据模型 —— 对应 ARCHITECTURE.md 第 3 节。
 * 与内容包的 JSON Schema 一一对应，前端所有模块共用这套类型。
 */

/** KnowledgePoint —— 图谱节点，来自 meta.json */
export interface KnowledgePoint {
  id: string;
  subject: string;
  edition: string;
  grade: number;
  semester: number;
  chapter: string;
  /** 章节目录代码，用于路由 content/{...}/{chapterCode}/{slug} */
  chapterCode: string;
  title: string;
  prerequisites: string[];
  difficulty: number; // 1-5，与年级解耦
  cognitive_level: string;
  tags: string[];
  source?: string;
  /** 目录 slug，用于路由 /math/.../{slug} */
  slug: string;
  /** stub = 占位节点，只有 meta，无完整内容包 */
  status?: "stub" | "complete";
}

/** Pitfall —— 疑难点/易错点，来自 pitfalls.json */
export interface Pitfall {
  id: string;
  kp_id: string;
  wrong_pattern: string;
  root_cause: string;
  fix_strategy: string;
  countermeasure_q_ids: string[];
}

/** Question —— 题目，来自 questions.json */
export interface Question {
  id: string;
  kp_ids: string[];
  type: "选择" | "填空" | "解答" | "综合与实践" | string;
  difficulty: number;
  stem: string;
  answer: string;
  /** L1 点醒 / L2 关键步骤 / L3 完整思路 */
  scaffold_hints: string[];
  pitfall_ids: string[];
  source: string;
  edition: string;
}

/** 一个知识点的完整内容包，供详情页一次性消费 */
export interface ContentPackage {
  kp: KnowledgePoint;
  /** concept.md 原文（Markdown） */
  concept: string;
  pitfalls: Pitfall[];
  questions: Question[];
  /** scaffold.md 原文（Markdown） */
  scaffold: string;
  complete: boolean;
}

/** 图谱可视化用的一条依赖边 */
export interface GraphEdge {
  from: string; // 前置知识点 id
  to: string; // 后继知识点 id
}

/** 教材目录（来自 A 类整册目录核实调研） */
export interface CatalogSection {
  no: string;
  title: string;
  kp_ids: string[];
}

export interface CatalogChapter {
  code: string;
  title: string;
  sections: CatalogSection[];
}

export interface SemesterCatalog {
  subject: string;
  edition: string;
  grade: number;
  semester: number;
  research_date: string;
  source_doc: string;
  cohorts: Record<string, string>;
  chapters: CatalogChapter[];
  version_diff: { old: string; new: string }[];
  pending_verification: string[];
}

/** 详情页「上一节 / 下一节」导航项 */
export interface LessonLink {
  title: string;
  label: string;
  href: string;
}
