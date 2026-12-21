"use client";

import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

/** 轻量 Markdown 渲染：GFM 表格 + 基础排版，样式见 globals.css .md-body */
export default function Markdown({ content }: { content: string }) {
  return (
    <div className="md-body">
      <ReactMarkdown remarkPlugins={[remarkGfm]}>{content}</ReactMarkdown>
    </div>
  );
}
