"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { DEFAULT_MAP_HREF } from "@/lib/href";

const LINKS = [
  { href: "/", label: "首页" },
  { href: DEFAULT_MAP_HREF, label: "数学地图" },
  { href: "/physics/g8/s1", label: "物理地图" },
  { href: "/chemistry/g8/s1", label: "化学地图" },
  { href: "/english/g6/s1", label: "英语地图" },
  { href: "/question-bank", label: "题型库" },
];

export default function SiteNav() {
  const pathname = usePathname();

  return (
    <nav className="site-nav">
      <div className="site-nav-inner">
        <Link className="logo" href="/">
          上海版中学学习站
        </Link>
        <div className="links">
          {LINKS.map((l) => (
            <Link
              key={l.href}
              href={l.href}
              style={
                pathname === l.href || (l.href !== "/" && pathname.startsWith(l.href))
                  ? { background: "var(--brand-soft)", color: "var(--brand)" }
                  : undefined
              }
            >
              {l.label}
            </Link>
          ))}
        </div>
      </div>
    </nav>
  );
}
