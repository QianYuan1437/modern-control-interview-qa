#!/usr/bin/env python3
"""Extract local course PDFs for private analysis and build a page-level topic map.

Raw text is written to notes/extracted/ and ignored by Git.  The committed report
contains only filenames, page counts, extraction quality, and topic-to-page maps;
the course PDFs and full extracted text are never published.
"""
from __future__ import annotations

import argparse
from pathlib import Path

from pypdf import PdfReader


TOPICS = {
    "课程结构": ["本章", "主要内容", "小结"],
    "状态空间描述": ["状态变量", "状态向量", "状态空间表达式", "传递函数"],
    "状态方程求解": ["状态转移矩阵", "矩阵指数", "凯莱", "拉普拉斯"],
    "离散系统": ["离散系统", "离散化", "采样周期", "脉冲传递"],
    "能控性": ["能控性", "可控性", "能控矩阵", "格拉姆"],
    "能观性": ["能观性", "可观性", "能观矩阵"],
    "结构与实现": ["对偶原理", "最小实现", "约当", "规范分解", "结构分解"],
    "稳定性": ["李雅普诺夫", "Lyapunov", "渐近稳定", "正定", "负定"],
    "状态反馈": ["状态反馈", "极点配置", "闭环极点", "镇定"],
    "状态观测器": ["观测器", "龙伯格", "Luenberger", "分离原理"],
    "跟踪与解耦": ["积分控制", "参考输入", "系统解耦", "解耦控制"],
    "最优控制": ["最优控制", "变分法", "极小值原理", "Hamilton", "哈密顿"],
    "LQR / Riccati": ["线性二次型", "Riccati", "黎卡提", "LQR"],
}


def compact_pages(pages: list[int]) -> str:
    if not pages:
        return "—"
    ranges: list[str] = []
    start = previous = pages[0]
    for page in pages[1:]:
        if page == previous + 1:
            previous = page
            continue
        ranges.append(str(start) if start == previous else f"{start}–{previous}")
        start = previous = page
    ranges.append(str(start) if start == previous else f"{start}–{previous}")
    return ", ".join(ranges)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("course_dir", type=Path)
    parser.add_argument("--report", type=Path, default=Path("notes/course_extraction_report.md"))
    parser.add_argument("--raw-dir", type=Path, default=Path("notes/extracted"))
    args = parser.parse_args()

    pdfs = sorted(args.course_dir.glob("*.pdf"))
    if not pdfs:
        raise SystemExit(f"No PDFs found in {args.course_dir}")

    args.raw_dir.mkdir(parents=True, exist_ok=True)
    report = [
        "# 现代控制理论课件抽取报告",
        "",
        "> 本报告仅记录本地课件的结构与主题页码。原 PDF 和完整抽取文本不进入仓库。",
        "",
        "| 文件 | 页数 | 可抽取字符 | 低文本页（<20字） |",
        "|---|---:|---:|---:|",
    ]
    details: list[str] = []

    for pdf_path in pdfs:
        reader = PdfReader(str(pdf_path))
        page_texts = [
            (page.extract_text() or "")
            .encode("utf-8", errors="replace")
            .decode("utf-8")
            .strip()
            for page in reader.pages
        ]
        raw_path = args.raw_dir / f"{pdf_path.stem}.txt"
        raw_path.write_text(
            "\n\n".join(f"===== PDF PAGE {i} =====\n{text}" for i, text in enumerate(page_texts, 1)),
            encoding="utf-8",
        )
        char_count = sum(len(text) for text in page_texts)
        low_text = sum(len(text) < 20 for text in page_texts)
        report.append(f"| {pdf_path.name} | {len(page_texts)} | {char_count} | {low_text} |")

        details.extend(["", f"## {pdf_path.stem}", "", "| 主题 | 命中 PDF 页码 |", "|---|---|"])
        for topic, keywords in TOPICS.items():
            pages = [
                index
                for index, text in enumerate(page_texts, 1)
                if any(keyword.lower() in text.lower() for keyword in keywords)
            ]
            details.append(f"| {topic} | {compact_pages(pages)} |")

    report.extend(details)
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text("\n".join(report) + "\n", encoding="utf-8")
    print(f"wrote {args.report} and {len(pdfs)} private raw-text files")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
