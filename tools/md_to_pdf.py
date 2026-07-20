#!/usr/bin/env python3
"""
SM-research 投研报告 Markdown -> PDF 转换脚本 (Edge 排版版)

核心思路参考 deep-research 的 PDF 生成器：先用 markdown 库转 HTML，套用排版 CSS，
再用 Microsoft Edge headless 打印为 PDF。由浏览器排版引擎原生处理换行 / 分页 / 表格，
从根本上避免旧版 fpdf 手动布局导致的「文字溢出页面、信息缺失」问题。

用法:
    python md_to_pdf.py <报告.md> [报告.pdf] [--title "标题"] [--author "作者"]

依赖:
    pip install markdown
    Microsoft Edge (Windows 自带，无需额外安装)；找不到时回退到 Chrome/Chromium。
"""
import sys
import os
import re
import shutil
import subprocess
import argparse
import markdown

# ── 排版样式 (SM-research 品牌色) ──
CSS_TEMPLATE = """
@page {
    size: A4;
    margin: 20mm 18mm 18mm 18mm;

    @top-center {
        content: "HEADER_TEXT";
        font-family: "Microsoft YaHei", "微软雅黑", "SimHei", "黑体", sans-serif;
        font-size: 8pt;
        color: #95a5a6;
        border-bottom: 0.5pt solid #eaecee;
        padding-bottom: 3mm;
    }

    @bottom-center {
        content: "第 " counter(page) " / " counter(pages) " 页";
        font-family: "Microsoft YaHei", "微软雅黑", "SimHei", "黑体", sans-serif;
        font-size: 8pt;
        color: #95a5a6;
        border-top: 0.8pt solid #1a5276;
        padding-top: 2mm;
    }
}

@page :first {
    @top-center { content: none; }
    @bottom-center { content: none; }
}

body {
    font-family: "Microsoft YaHei", "微软雅黑", "SimHei", "黑体", "SimSun", sans-serif;
    font-size: 10.5pt;
    line-height: 1.8;
    color: #2c3e50;
    text-align: justify;
    /* 兜底: 长英文 / URL / 无空格串也必须换行, 绝不允许溢出 */
    word-break: break-word;
    overflow-wrap: anywhere;
}

h1 {
    font-size: 20pt;
    color: #1a5276;
    margin-top: 4mm;
    margin-bottom: 6mm;
    padding-bottom: 3mm;
    border-bottom: 2pt solid #1a5276;
    font-weight: bold;
    page-break-after: avoid;
}

h2 {
    font-size: 14pt;
    color: #2471a3;
    margin-top: 8mm;
    margin-bottom: 4mm;
    font-weight: bold;
    page-break-after: avoid;
}

h3 {
    font-size: 12pt;
    color: #2c3e50;
    margin-top: 5mm;
    margin-bottom: 3mm;
    font-weight: bold;
    page-break-after: avoid;
}

h4 {
    font-size: 11pt;
    color: #5b2c6f;
    margin-top: 4mm;
    margin-bottom: 2mm;
    font-weight: bold;
    page-break-after: avoid;
}

p {
    margin-top: 1.5mm;
    margin-bottom: 1.5mm;
    orphans: 3;
    widows: 3;
}

/* 整段加粗的关键结论 -> 红色强调 (markdown 中独立的 **文本** 段落) */
p.key {
    color: #c0392b;
    font-weight: bold;
    font-size: 10.5pt;
}

strong, b {
    font-weight: bold;
    color: #1a252f;
}

blockquote {
    margin: 4mm 0;
    padding: 3mm 4mm 3mm 10mm;
    background: #f4f9fc;
    border-left: 3pt solid #2471a3;
    color: #34495e;
    font-size: 10pt;
    border-radius: 2pt;
    page-break-inside: avoid;
}
blockquote p {
    margin: 1mm 0;
}

code {
    font-family: "Courier New", Consolas, monospace;
    background: #fdf2e9;
    color: #c0392b;
    padding: 0.5mm 1.5mm;
    border-radius: 2pt;
    font-size: 9pt;
    word-break: break-word;
}

pre {
    background: #f4f6f7;
    padding: 4mm;
    border-radius: 3pt;
    margin: 4mm 0;
    font-family: "Courier New", Consolas, monospace;
    font-size: 9pt;
    color: #505050;
    line-height: 1.5;
    /* 代码块必须换行, 不能横向溢出 */
    white-space: pre-wrap;
    word-break: break-word;
    overflow-wrap: anywhere;
    page-break-inside: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin: 4mm 0;
    font-size: 9.5pt;
    table-layout: auto;
    page-break-inside: auto;
}
thead th {
    background: #1a5276;
    color: white;
    padding: 2.5mm 3mm;
    text-align: left;
    font-weight: bold;
    word-break: break-word;
}
tbody td {
    padding: 2mm 3mm;
    border-bottom: 0.5pt solid #bdc3c7;
    word-break: break-word;
    vertical-align: top;
}
tbody tr:nth-child(even) {
    background: #f8f9fa;
}

hr {
    border: none;
    border-top: 0.5pt solid #bdc3c7;
    margin: 5mm 0;
}

ul, ol {
    margin: 2mm 0;
    padding-left: 8mm;
}
li {
    margin-bottom: 1mm;
    page-break-inside: avoid;
}

a {
    color: #2471a3;
    text-decoration: none;
    word-break: break-word;
}
"""


# 一些 markdown/报告里常见的"字体缺字"或易错符号, 统一替换为 ASCII 等价物,
# 保证在黑白 PDF 里稳定显示 (不依赖 emoji/特殊字形渲染)。
GLYPH_REPLACEMENTS = {
    '−': '-', '–': '-', '—': '-', '‑': '-',
    '✓': '[OK]', '✅': '[OK]', '❌': '[NO]', '⚠': '[!]', '⚠️': '[!]',
    '⭐': '*', '★': '*', '☆': 'o',
    '🟢': '[OK]', '🟡': '[!]', '🟠': '[!]', '🔴': '[XX]', '⬜': '[--]',
    '📌': '>>', '📋': '[]', '📊': '[]', '📈': '[]', '📉': '[]',
    '🎯': '=>', '👀': '..', '🏢': '', '💼': '',
    '📮': '>>', '🔬': '>>', '🧠': '>>',
    '\u00a0': ' ', '\u200b': '',
}


def md_to_html(md_text, title=""):
    """Markdown -> 带 SM-research 排版样式的 HTML"""
    # 字形替换
    for old, new in GLYPH_REPLACEMENTS.items():
        md_text = md_text.replace(old, new)

    html_body = markdown.markdown(
        md_text,
        extensions=['tables', 'fenced_code', 'nl2br'],
        output_format='html5',
    )

    # 提取首个 h1 作为页眉标题
    if not title:
        m = re.search(r'<h1>(.*?)</h1>', html_body, flags=re.S)
        if m:
            title = re.sub(r'<[^>]+>', '', m.group(1)).strip()

    # 独立的 **文本** 段落 -> 红色关键段落
    html_body = re.sub(
        r'<p>\s*<strong>(.*?)</strong>\s*</p>',
        r'<p class="key">\1</p>',
        html_body, flags=re.S,
    )

    header_text = f"{title}  |  SM-research 投研报告" if title else "SM-research 投研报告"
    css = CSS_TEMPLATE.replace("HEADER_TEXT", header_text)

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <style>{css}</style>
</head>
<body>
{html_body}
</body>
</html>"""
    return full_html, title


def find_browser():
    """优先 Edge, 回退 Chrome/Chromium (Windows 自带 Edge, 无需额外安装)"""
    candidates = [
        "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Microsoft/Edge/Application/msedge.exe",
        "C:/Program Files/Google/Chrome/Application/chrome.exe",
        "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe",
    ]
    for p in candidates:
        if os.path.exists(p):
            return p, "edge" if "edge" in p.lower() else "chrome"
    for cmd in ("msedge", "chrome", "chromium", "google-chrome"):
        found = shutil.which(cmd)
        if found:
            return found, "edge" if "edge" in found.lower() else "chrome"
    raise RuntimeError("找不到 Microsoft Edge 或 Chrome 浏览器, 无法生成 PDF")


def html_to_pdf(html_path, pdf_path):
    exe, kind = find_browser()
    abs_html = os.path.abspath(html_path).replace('\\', '/')
    abs_pdf = os.path.abspath(pdf_path)
    file_uri = f"file:///{abs_html}"

    if kind == "edge":
        cmd = [
            exe, "--headless=new", "--disable-gpu",
            f"--print-to-pdf={abs_pdf}",
            "--no-pdf-header-footer",
            file_uri,
        ]
    else:  # chrome
        cmd = [
            exe, "--headless=new", "--disable-gpu",
            f"--print-to-pdf={abs_pdf}",
            "--no-pdf-header-footer",
            file_uri,
        ]

    result = subprocess.run(
        cmd, capture_output=True, text=True,
        timeout=180, encoding='utf-8', errors='replace',
    )
    if not os.path.exists(abs_pdf):
        raise RuntimeError(f"浏览器打印 PDF 失败: {result.stderr}")
    return abs_pdf


def process(md_file, pdf_file, title=None, author=None):
    with open(md_file, 'r', encoding='utf-8') as f:
        md_text = f.read()

    html, detected_title = md_to_html(md_text, title or "")
    if not title and detected_title:
        title = detected_title

    html_path = pdf_file.replace('.pdf', '.html')
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(html)

    html_to_pdf(html_path, pdf_file)

    # 中间 HTML 仅用于调试, 生成 PDF 后清理
    try:
        os.remove(html_path)
    except OSError:
        pass

    return pdf_file


def main():
    parser = argparse.ArgumentParser(description="SM-research 投研报告 Markdown -> PDF")
    parser.add_argument("input", help="输入的 Markdown 文件路径")
    parser.add_argument("output", nargs='?', default=None, help="输出的 PDF 文件路径")
    parser.add_argument("--title", default=None, help="报告标题 (覆盖自动提取)")
    parser.add_argument("--author", default=None, help="作者名 (预留, 暂未使用封面)")
    args = parser.parse_args()

    md_file = args.input
    pdf_file = args.output or (md_file.rsplit('.', 1)[0] + '.pdf')

    process(md_file, pdf_file, title=args.title, author=args.author)

    size_kb = os.path.getsize(pdf_file) / 1024
    print(f"[OK] PDF 已生成: {pdf_file} ({size_kb:.1f} KB)")


if __name__ == '__main__':
    main()
