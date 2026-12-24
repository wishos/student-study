/**
 * 内容数据层 —— 构建时从 content/ 目录读取全部学期内容包，组装知识点与依赖图谱。
 *
 * 契约来源：docs/ARCHITECTURE.md 4.1 目录契约 + scripts/validate_pack.py 的字段约定。
 * 本模块只在服务端（Server Component / build 阶段）调用，不打包进客户端。
 *
 * 数据根：content/{subject}/{edition}/g{年级}/s{学期}/
 *   ├── catalog.json          整册教材目录（调研产出）
 *   └── c{章}/{kp-slug}/      知识点内容包（五文件）
 * 调研原文放在 docs/research/，不入图谱。
 *
 * 学科由 subject 参数区分（math / physics / ...），默认 math；
 * 各函数不传 subject 时保持单学科行为，传值时按对应目录读取。
 * 扫描范围为该学科全部学期，知识点自带 grade/semester，页面按需过滤。
 */
import fs from "node:fs";
import path from "node:path";
import { semestersOf, subjectLabel } from "./href";
import type {
  ContentPackage,
  GraphEdge,
  KnowledgePoint,
  LessonLink,
  Pitfall,
  Question,
  SemesterCatalog,
} from "./types";

/** 内容总根：其下按 content/{subject}/{edition}/ 划分 */
const CONTENT_BASE = path.join(process.cwd(), "content");

/** 默认学科与 edition（数学为首个落地学科） */
export const DEFAULT_SUBJECT = "math";
export const DEFAULT_EDITION = "sh-jh-2024-54";

/** 学科内容根目录：content/{subject}/{edition}/，其下有 g{年级}/s{学期}/ */
function contentRoot(subject: string, edition = DEFAULT_EDITION): string {
  return path.join(CONTENT_BASE, subject, edition);
}

/** 目录正则 */
const GRADE_RE = /^g\d+$/;
const SEMESTER_RE = /^s[12]$/;
const SLUG_RE = /^[a-z0-9][a-z0-9-]*$/;
/** 章节目录：c1 / c2 / c3…（综合与实践不是知识点章，不入图谱） */
const CHAPTER_RE = /^c\d+$/;

/** 学期定位：知识点目录的父链相对 CONTENT_ROOT 为 g 数字 / s 数字 两级 */
export interface SemesterRef {
  grade: number;
  semester: number;
}

function readJson<T>(file: string): T | null {
  try {
    const raw = fs.readFileSync(file, "utf-8");
    return JSON.parse(raw) as T;
  } catch {
    return null;
  }
}

function readText(file: string): string {
  try {
    return fs.readFileSync(file, "utf-8");
  } catch {
    return "";
  }
}

/** 从 meta.json 的 id 中解析出 kp 序号，用于稳定排序 */
function kpOrder(id: string): number {
  const m = id.match(/kp(\d+)$/);
  return m ? parseInt(m[1], 10) : 999;
}

/** 列出全部学期目录引用，按年级、学期排序 */
function listSemesters(subject = DEFAULT_SUBJECT): SemesterRef[] {
  const root = contentRoot(subject);
  if (!fs.existsSync(root)) return [];
  const refs: SemesterRef[] = [];
  for (const g of fs.readdirSync(root, { withFileTypes: true })) {
    if (!g.isDirectory() || !GRADE_RE.test(g.name)) continue;
    const grade = parseInt(g.name.slice(1), 10);
    const gradeDir = path.join(root, g.name);
    for (const s of fs.readdirSync(gradeDir, { withFileTypes: true })) {
      if (!s.isDirectory() || !SEMESTER_RE.test(s.name)) continue;
      refs.push({ grade, semester: parseInt(s.name.slice(1), 10) });
    }
  }
  return refs.sort((a, b) => a.grade - b.grade || a.semester - b.semester);
}

/** 某学期根路径 */
function semesterRoot(
  grade: number,
  semester: number,
  subject = DEFAULT_SUBJECT
): string {
  return path.join(contentRoot(subject), `g${grade}`, `s${semester}`);
}

/** 列出某学期下所有章节目录代码 */
function listChapterCodes(
  grade: number,
  semester: number,
  subject = DEFAULT_SUBJECT
): string[] {
  const root = semesterRoot(grade, semester, subject);
  if (!fs.existsSync(root)) return [];
  return fs
    .readdirSync(root, { withFileTypes: true })
    .filter((e) => e.isDirectory() && CHAPTER_RE.test(e.name))
    .map((e) => e.name)
    .sort((a, b) => parseInt(a.slice(1)) - parseInt(b.slice(1)));
}

/** 读取某学期整册教材目录 */
export function loadCatalog(
  grade = 6,
  semester = 1,
  subject = DEFAULT_SUBJECT
): SemesterCatalog | null {
  return readJson<SemesterCatalog>(
    path.join(semesterRoot(grade, semester, subject), "catalog.json")
  );
}

/** 从 meta.json 组装 KnowledgePoint（含 stub 占位） */
function toKnowledgePoint(
  meta: Record<string, unknown>,
  slug: string,
  chapterCode: string
): KnowledgePoint {
  return {
    id: String(meta.id),
    subject: String(meta.subject ?? DEFAULT_SUBJECT),
    edition: String(meta.edition ?? DEFAULT_EDITION),
    grade: Number(meta.grade ?? 6),
    semester: Number(meta.semester ?? 1),
    chapter: String(meta.chapter ?? ""),
    chapterCode,
    title: String(meta.title ?? slug),
    prerequisites: Array.isArray(meta.prerequisites)
      ? (meta.prerequisites as string[])
      : [],
    difficulty: Number(meta.difficulty ?? 3),
    cognitive_level: String(meta.cognitive_level ?? ""),
    tags: Array.isArray(meta.tags) ? (meta.tags as string[]) : [],
    source: typeof meta.source === "string" ? meta.source : undefined,
    slug,
    status: meta.status === "stub" ? "stub" : "complete",
  };
}

/**
 * 读取知识点（含所有章节与 stub 占位）。
 * 不传学期参数 = 全部学期；传 grade/semester = 仅该学期。
 * 按 年级→学期→章→kp 序号 排序。
 */
export function loadAllKnowledgePoints(
  grade?: number,
  semester?: number,
  subject = DEFAULT_SUBJECT
): KnowledgePoint[] {
  const kps: KnowledgePoint[] = [];
  const refs = listSemesters(subject).filter(
    (r) => (grade === undefined || r.grade === grade) &&
           (semester === undefined || r.semester === semester)
  );
  for (const ref of refs) {
    for (const chapterCode of listChapterCodes(ref.grade, ref.semester, subject)) {
      const chapterRoot = path.join(semesterRoot(ref.grade, ref.semester, subject), chapterCode);
      for (const entry of fs.readdirSync(chapterRoot, { withFileTypes: true })) {
        if (!entry.isDirectory() || !SLUG_RE.test(entry.name)) continue;
        const meta = readJson<Record<string, unknown>>(
          path.join(chapterRoot, entry.name, "meta.json")
        );
        if (!meta || typeof meta.id !== "string") continue;
        kps.push(toKnowledgePoint(meta, entry.name, chapterCode));
      }
    }
  }
  return kps.sort(
    (a, b) =>
      a.grade - b.grade ||
      a.semester - b.semester ||
      a.chapterCode.localeCompare(b.chapterCode, undefined, { numeric: true }) ||
      kpOrder(a.id) - kpOrder(b.id)
  );
}

/** 按 slug 读取单个知识点的完整内容包；可传章代码与学期精确定位 */
export function loadPackageBySlug(
  slug: string,
  chapterCode?: string,
  grade = 6,
  semester = 1,
  subject = DEFAULT_SUBJECT
): ContentPackage | null {
  if (!SLUG_RE.test(slug)) return null;
  const root = semesterRoot(grade, semester, subject);
  const chapters = chapterCode
    ? [chapterCode]
    : listChapterCodes(grade, semester, subject);

  for (const chapter of chapters) {
    const dir = path.join(root, chapter, slug);
    if (!fs.existsSync(dir)) continue;

    const meta = readJson<Record<string, unknown>>(path.join(dir, "meta.json"));
    if (!meta || typeof meta.id !== "string") continue;

    const isStub = meta.status === "stub";
    const pitfalls = isStub
      ? []
      : readJson<Pitfall[]>(path.join(dir, "pitfalls.json")) ?? [];
    const questions = isStub
      ? []
      : readJson<Question[]>(path.join(dir, "questions.json")) ?? [];

    return {
      kp: toKnowledgePoint(meta, slug, chapter),
      concept: isStub ? "" : readText(path.join(dir, "concept.md")),
      pitfalls,
      questions,
      scaffold: isStub ? "" : readText(path.join(dir, "scaffold.md")),
      complete: !isStub,
    };
  }
  return null;
}

/** 列出全部学科（按 content/ 下目录发现，用于首页学科入口） */
export function listSubjects(): string[] {
  if (!fs.existsSync(CONTENT_BASE)) return [];
  return fs
    .readdirSync(CONTENT_BASE, { withFileTypes: true })
    .filter((e) => e.isDirectory() && fs.existsSync(path.join(CONTENT_BASE, e.name)))
    .map((e) => e.name)
    .sort();
}

/** 按知识点 id 定位内容包（自动解析学科与学期） */
export function loadPackageById(id: string): ContentPackage | null {
  const subjects = listSubjects();
  for (const subject of subjects) {
    const kps = loadAllKnowledgePoints(undefined, undefined, subject);
    const kp = kps.find((k) => k.id === id);
    if (kp) {
      return loadPackageBySlug(
        kp.slug,
        kp.chapterCode,
        kp.grade,
        kp.semester,
        subject
      );
    }
  }
  return null;
}

/** 知识点的站点路由（统一构造，避免各处硬编码） */
export function kpHref(kp: KnowledgePoint): string {
  return `/${kp.subject}/g${kp.grade}/s${kp.semester}/${kp.chapterCode}/${kp.slug}`;
}

/**
 * 构建依赖图的边集：prerequisites → 当前知识点。
 * 只保留两端都存在的边（脏数据容错），支持跨章、跨学期依赖。
 */
export function buildGraphEdges(kps: KnowledgePoint[]): GraphEdge[] {
  const ids = new Set(kps.map((k) => k.id));
  const edges: GraphEdge[] = [];
  for (const kp of kps) {
    for (const pre of kp.prerequisites) {
      if (ids.has(pre)) edges.push({ from: pre, to: kp.id });
    }
  }
  return edges;
}

/**
 * 按依赖深度分层，供 DAG 可视化布局使用。
 * 根节点（无前置或前置不存在）在第 0 层；其余节点层数 = 所有前置层数最大值 + 1。
 */
export function buildGraphLayers(kps: KnowledgePoint[]): Map<string, number> {
  const byId = new Map(kps.map((k) => [k.id, k]));
  const layers = new Map<string, number>();
  const visiting = new Set<string>();

  function depth(id: string): number {
    if (layers.has(id)) return layers.get(id)!;
    if (visiting.has(id)) return 0; // 环检测容错
    visiting.add(id);
    const kp = byId.get(id);
    const d = kp && kp.prerequisites.length
      ? Math.max(...kp.prerequisites.filter((p) => byId.has(p)).map(depth)) + 1
      : 0;
    visiting.delete(id);
    layers.set(id, d);
    return d;
  }

  kps.forEach((k) => depth(k.id));
  return layers;
}

/** 全量题目（去重后），供题型库使用；stub 无题目 */
export function loadAllQuestions(subject = DEFAULT_SUBJECT): Question[] {
  const kps = loadAllKnowledgePoints(undefined, undefined, subject);
  const questions: Question[] = [];
  for (const kp of kps) {
    if (kp.status === "stub") continue;
    const pkg = loadPackageBySlug(
      kp.slug,
      kp.chapterCode,
      kp.grade,
      kp.semester,
      subject
    );
    if (pkg) questions.push(...pkg.questions);
  }
  return questions;
}

/** 详情页展示用：剔除 scaffold.md 素材，避免未展示文本随组件数据下发 */
export function toDisplayPackage(pkg: ContentPackage) {
  const { scaffold: _scaffold, ...display } = pkg;
  return display;
}

/**
 * 按教材目录原始顺序展开某学科全部知识点（跨学期连续）。
 * 以 catalog.json 的 chapters → sections → kp_ids 为准，
 * 因为个别历史手写包的 kp 序号与教材顺序并不一致。
 */
export function orderedKnowledgePoints(subject = DEFAULT_SUBJECT): KnowledgePoint[] {
  const byId = new Map(
    loadAllKnowledgePoints(undefined, undefined, subject).map((k) => [k.id, k])
  );
  const ordered: KnowledgePoint[] = [];
  for (const ref of listSemesters(subject)) {
    const catalog = loadCatalog(ref.grade, ref.semester, subject);
    if (!catalog) continue;
    for (const ch of catalog.chapters) {
      for (const sec of ch.sections) {
        for (const id of sec.kp_ids) {
          const kp = byId.get(id);
          if (kp) ordered.push(kp);
        }
      }
    }
  }
  return ordered;
}

/** 知识点详情页的「上一节 / 下一节」导航，按教材目录顺序跨学期连续 */
export function neighborKnowledgePoints(kp: KnowledgePoint): {
  prev: LessonLink | null;
  next: LessonLink | null;
} {
  const subject = kp.subject || DEFAULT_SUBJECT;
  const list = orderedKnowledgePoints(subject);
  const idx = list.findIndex((k) => k.id === kp.id);
  if (idx < 0) return { prev: null, next: null };

  const toLink = (k: KnowledgePoint): LessonLink => {
    const catalog = loadCatalog(k.grade, k.semester, k.subject || subject);
    let sectionNo = "";
    for (const ch of catalog?.chapters ?? []) {
      for (const sec of ch.sections) {
        if (sec.kp_ids.includes(k.id)) sectionNo = sec.no;
      }
    }
    const semLabel =
      semestersOf(k.subject || subject).find(
        (s) => s.grade === k.grade && s.semester === k.semester
      )?.label ?? `g${k.grade}s${k.semester}`;
    return {
      title: k.title,
      label: sectionNo ? `${semLabel} · ${sectionNo}` : semLabel,
      href: kpHref(k),
    };
  };

  return {
    prev: idx > 0 ? toLink(list[idx - 1]) : null,
    next: idx < list.length - 1 ? toLink(list[idx + 1]) : null,
  };
}

export interface SidebarItem {
  no: string;
  title: string;
  href: string;
  active: boolean;
}

export interface SidebarChapter {
  title: string;
  items: SidebarItem[];
}

export interface SidebarData {
  subject: string;
  subjectName: string;
  semesterLabel: string;
  semesters: { label: string; href: string; active: boolean }[];
  chapters: SidebarChapter[];
}

/**
 * 详情页左侧目录：默认展示当前学科、当前学期的教材原始章节与小节。
 * 学期切换指向该学期第一个知识点，保持连续学习路径。
 */
export function loadSidebarData(
  subject: string,
  grade: number,
  semester: number,
  currentKpId: string
): SidebarData {
  const catalog = loadCatalog(grade, semester, subject);
  const kps = loadAllKnowledgePoints(grade, semester, subject);
  const byId = new Map(kps.map((k) => [k.id, k]));

  const chapters: SidebarChapter[] = [];
  for (const ch of catalog?.chapters ?? []) {
    const items: SidebarItem[] = [];
    for (const sec of ch.sections) {
      for (const id of sec.kp_ids) {
        const kp = byId.get(id);
        if (!kp) continue;
        items.push({
          no: sec.no,
          title: kp.title,
          href: kpHref(kp),
          active: id === currentKpId,
        });
      }
    }
    if (items.length) chapters.push({ title: ch.title, items });
  }

  // 该学科各学期的首节链接
  const firstBySemester = new Map<string, string>();
  for (const kp of orderedKnowledgePoints(subject)) {
    const key = `${kp.grade}/${kp.semester}`;
    if (!firstBySemester.has(key)) firstBySemester.set(key, kpHref(kp));
  }

  const semesters = semestersOf(subject).map((s) => ({
    label: s.label,
    href: firstBySemester.get(`${s.grade}/${s.semester}`) ??
      semesterMapHrefLocal(subject, s.grade, s.semester),
    active: s.grade === grade && s.semester === semester,
  }));

  return {
    subject,
    subjectName: subjectLabel(subject),
    semesterLabel:
      semesters.find((s) => s.active)?.label ?? `g${grade}s${semester}`,
    semesters,
    chapters,
  };
}

function semesterMapHrefLocal(subject: string, grade: number, semester: number) {
  return `/${subject}/g${grade}/s${semester}`;
}
