import { notFound } from "next/navigation";
import { loadAllKnowledgePoints, loadPackageBySlug, neighborKnowledgePoints, toDisplayPackage } from "@/lib/content";
import KpDetail from "@/components/KpDetail";

/** 知识点详情页：动态学期 + 章 + slug，服务端读内容包 */
export default async function KpDetailPage({
  params,
}: {
  params: Promise<{ grade: string; semester: string; chapter: string; slug: string }>;
}) {
  const { grade: g, semester: s, chapter, slug } = await params;
  if (!/^g\d+$/.test(g) || !/^s[12]$/.test(s) || !/^c\d+$/.test(chapter)) notFound();

  const grade = parseInt(g.slice(1), 10);
  const semester = parseInt(s.slice(1), 10);
  const pkg = loadPackageBySlug(slug, chapter, grade, semester, "math");
  if (!pkg || pkg.kp.subject !== "math") notFound();

  const kps = loadAllKnowledgePoints(undefined, undefined, "math");
  const { prev, next } = neighborKnowledgePoints(pkg.kp);
  return <KpDetail pkg={toDisplayPackage(pkg)} allKps={kps} prev={prev} next={next} />;
}
