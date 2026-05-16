#!/usr/bin/env python3
"""校验软考架构论文各部分字数是否符合规范。

用法: python3 validate-wordcount.py <论文文件.md>

退出码:
  0 - 全部通过
  1 - 存在不合规项（摘要<120字或正文<1200字为致命错误）
  2 - 文件不存在或解析失败
"""

import re
import sys


def count_chinese_chars(text: str) -> int:
    """统计中文字符数（含中文标点），去除空白和英文标点。"""
    # 去掉 markdown 标记符号
    text = re.sub(r'[#*>`\-|]', '', text)
    # 统计中文字符 + 中文标点
    cn_chars = re.findall(r'[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]', text)
    return len(cn_chars)


def extract_sections(content: str) -> dict:
    """从 markdown 论文中提取摘要、正文、结束语三个部分。"""
    sections = {}

    # 尝试匹配 "## 摘要" 或 "**摘要：**" 等格式
    abstract_match = re.search(
        r'(?:^##\s*摘要|^\*\*摘要[：:]\*\*)', content, re.MULTILINE
    )
    body_match = re.search(
        r'(?:^##\s*正文|^\*\*正文[：:]\*\*)', content, re.MULTILINE
    )
    conclusion_match = re.search(
        r'(?:^##\s*结束语|^\*\*结束语[：:]\*\*)', content, re.MULTILINE
    )

    if abstract_match:
        start = abstract_match.end()
        end = body_match.start() if body_match else len(content)
        sections['摘要'] = content[start:end].strip()

    if body_match:
        start = body_match.end()
        end = conclusion_match.start() if conclusion_match else len(content)
        sections['正文'] = content[start:end].strip()

    if conclusion_match:
        start = conclusion_match.end()
        sections['结束语'] = content[start:].strip()

    return sections


def main():
    if len(sys.argv) < 2:
        print("用法: python3 validate-wordcount.py <论文文件.md>")
        sys.exit(2)

    filepath = sys.argv[1]
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"错误: 文件不存在 - {filepath}")
        sys.exit(2)

    sections = extract_sections(content)

    if not sections:
        print("错误: 未能识别论文结构（需包含 '## 摘要'、'## 正文'、'## 结束语' 标题）")
        sys.exit(2)

    # 规范阈值
    rules = {
        '摘要': {'min_fatal': 120, 'min_warn': 300, 'max_warn': 400, 'unit': '字'},
        '正文': {'min_fatal': 1200, 'min_warn': 2000, 'max_warn': 3000, 'unit': '字'},
        '结束语': {'min_fatal': 0, 'min_warn': 150, 'max_warn': 250, 'unit': '字'},
    }

    has_fatal = False
    print(f"📄 文件: {filepath}")
    print("=" * 50)

    for name, rule in rules.items():
        text = sections.get(name, '')
        count = count_chinese_chars(text)

        if not text:
            print(f"❌ {name}: 未找到该部分")
            has_fatal = True
            continue

        fatal = count < rule['min_fatal']
        under = count < rule['min_warn']
        over = count > rule['max_warn']

        if fatal:
            icon = '❌'
            status = f"致命: 不足{rule['min_fatal']}字，直接不及格!"
            has_fatal = True
        elif under:
            icon = '⚠️'
            status = f"偏少 (建议 {rule['min_warn']}-{rule['max_warn']}字)"
        elif over:
            icon = '⚠️'
            status = f"偏多 (建议 {rule['min_warn']}-{rule['max_warn']}字)"
        else:
            icon = '✅'
            status = "合格"

        print(f"{icon} {name}: {count}字 — {status}")

    print("=" * 50)
    if has_fatal:
        print("❌ 存在致命问题，论文将直接不及格!")
        sys.exit(1)
    else:
        print("✅ 字数校验通过")
        sys.exit(0)


if __name__ == '__main__':
    main()
