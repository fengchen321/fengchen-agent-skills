# fengchen-agent-skills

个人 Agent Skills 合集。基于 [Agent Skills 规范](https://agentskills.io/specification) 构建。

## 目录结构

```
.claude/skills/
├── arch-paper-outline-analyzer/           # 论文要点分析器
│   ├── SKILL.md
│   ├── templates/analysis-template.md
│   └── examples/
│       ├── topic-modeling.md
│       └── topic-architecture.md
├── arch-paper-generator/                  # 论文生成器
│   ├── SKILL.md
│   ├── templates/paper-template.md
│   ├── references/writing-guidelines.md
│   ├── scripts/validate-wordcount.py
│   └── examples/
│       ├── atam-evaluation-sample.md
│       └── system-testing-sample.md
├── arch-paper-reviewer/                   # 论文评审器
│   ├── SKILL.md
│   └── examples/review-sample.md
└── ...                                    # 更多 skill 持续添加中
```

## Skills 列表

### 软考 · 系统架构设计师论文

| Skill | 说明 | 触发方式 |
|-------|------|----------|
| `arch-paper-outline-analyzer` | 分析论文题目，输出要点陈述和写作指导 | 提供论文题目并要求分析 |
| `arch-paper-generator` | 生成符合考试要求的完整论文（摘要+正文） | 要求生成或辅助写作论文 |
| `arch-paper-reviewer` | 按官方评分标准审阅论文，输出评分和改进建议 | 提供论文要求评审 |

**典型流程：** 题目分析 → 论文生成 → 评审 → 迭代修改

**参考资料：**
- 《系统架构设计师教程》（第二版）— 清华大学出版社
- 《系统架构设计师 — 论文写作总复习资料》

> 评分标准、论文结构要求、写作规范、范文示例等内容均以上述资料为依据，仅供学习参考。

## 规范参考

所有 Skill 的 frontmatter 遵循 [Agent Skills 规范](https://agentskills.io/specification)。
