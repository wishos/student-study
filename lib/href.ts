/**
 * 站点路由构造器 —— 纯函数，不依赖 node:fs，客户端/服务端均可 import。
 * 集中管理学科、学期与知识点链接，避免各组件硬编码路径导致断链。
 */
import type { KnowledgePoint } from "./types";

export type SemesterItem = { grade: number; semester: number; label: string };

/** 数学：沪教版五四制 2024，六至九年级上下册 */
const MATH_SEMESTERS: SemesterItem[] = [
  { grade: 6, semester: 1, label: "六上" },
  { grade: 6, semester: 2, label: "六下" },
  { grade: 7, semester: 1, label: "七上" },
  { grade: 7, semester: 2, label: "七下" },
  { grade: 8, semester: 1, label: "八上" },
  { grade: 8, semester: 2, label: "八下" },
  { grade: 9, semester: 1, label: "九上" },
  { grade: 9, semester: 2, label: "九下" },
];

/** 物理：沪科版五四制 2024，物理自八年级起独立分科 */
const PHYSICS_SEMESTERS: SemesterItem[] = [
  { grade: 8, semester: 1, label: "八上" },
  { grade: 8, semester: 2, label: "八下" },
];

/** 化学：沪教版（上海五四制）2024，化学自八年级起独立分科 */
const CHEMISTRY_SEMESTERS: SemesterItem[] = [
  { grade: 8, semester: 1, label: "八上" },
  { grade: 8, semester: 2, label: "八下" },
  { grade: 9, semester: 1, label: "九上" },
  { grade: 9, semester: 2, label: "九下" },
];

/** 英语：牛津上海版五四制，英语自六年级起为独立分科，覆盖六至九年级 */
const ENGLISH_SEMESTERS: SemesterItem[] = [
  { grade: 6, semester: 1, label: "六上" },
  { grade: 6, semester: 2, label: "六下" },
  { grade: 7, semester: 1, label: "七上" },
  { grade: 7, semester: 2, label: "七下" },
  { grade: 8, semester: 1, label: "八上" },
  { grade: 8, semester: 2, label: "八下" },
  { grade: 9, semester: 1, label: "九上" },
  { grade: 9, semester: 2, label: "九下" },
];

/** 学科注册：名称、学期表、教材口径说明 */
export const SUBJECTS: Record<
  string,
  { label: string; semesters: SemesterItem[]; editionNote: string }
> = {
  math: { label: "数学", semesters: MATH_SEMESTERS, editionNote: "数学 · 沪教版五四制 2024" },
  physics: {
    label: "物理",
    semesters: PHYSICS_SEMESTERS,
    editionNote: "物理 · 沪科版五四制 2024",
  },
  chemistry: {
    label: "化学",
    semesters: CHEMISTRY_SEMESTERS,
    editionNote: "化学 · 沪教版五四制 2024",
  },
  english: {
    label: "英语",
    semesters: ENGLISH_SEMESTERS,
    editionNote: "英语 · 牛津上海版五四制",
  },
};

/** 数学学期表（兼容旧调用） */
export const SEMESTERS = MATH_SEMESTERS;

export function semestersOf(subject: string): SemesterItem[] {
  return SUBJECTS[subject]?.semesters ?? [];
}

export function subjectLabel(subject: string): string {
  return SUBJECTS[subject]?.label ?? subject;
}

export function semesterMapHref(
  grade: number,
  semester: number,
  subject = "math"
): string {
  return `/${subject}/g${grade}/s${semester}`;
}

/** 知识地图默认入口：数学六上 */
export const DEFAULT_MAP_HREF = semesterMapHref(6, 1, "math");

export function kpHref(
  kp: Pick<KnowledgePoint, "grade" | "semester" | "chapterCode" | "slug"> & {
    subject?: string;
  }
): string {
  const subject = kp.subject ?? "math";
  return `${semesterMapHref(kp.grade, kp.semester, subject)}/${kp.chapterCode}/${kp.slug}`;
}

/** 从任意地点构造知识点详情链接 */
export function makeKpHref(
  grade: number,
  semester: number,
  chapter: string,
  slug: string,
  subject = "math"
): string {
  return `${semesterMapHref(grade, semester, subject)}/${chapter}/${slug}`;
}
