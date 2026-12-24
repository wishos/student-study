import { notFound } from "next/navigation";
import { loadAllKnowledgePoints, loadPackageBySlug, loadSidebarData, neighborKnowledgePoints, toDisplayPackage } from "@/lib/content";
import KpDetail from "@/components/KpDetail";
import LessonSidebar from "@/components/LessonSidebar";

const SUBJECT = "chemistry";

/** 化学知识点详情页 */
export default async function ChemistryKpDetailPage({
  params,
}: {
  params: Promise<{ grade: string; semester: string; chapter: string; slug: string }>;
}) {
  const { grade: g, semester: s, chapter, slug } = await params;
  if (!/^g\d+$/.test(g) || !/^s[12]$/.test(s) || !/^c\d+$/.test(chapter)) notFound();

  const grade = parseInt(g.slice(1), 10);
  const semester = parseInt(s.slice(1), 10);
  const pkg = loadPackageBySlug(slug, chapter, grade, semester, SUBJECT);
  if (!pkg || pkg.kp.subject !== SUBJECT) notFound();

  const kps = loadAllKnowledgePoints(undefined, undefined, SUBJECT);
  const { prev, next } = neighborKnowledgePoints(pkg.kp);
  const sidebar = loadSidebarData(SUBJECT, grade, semester, pkg.kp.id);
  return (
    <div className="detail-layout">
      <LessonSidebar data={sidebar} />
      <KpDetail pkg={toDisplayPackage(pkg)} allKps={kps} prev={prev} next={next} />
    </div>
  );
}
