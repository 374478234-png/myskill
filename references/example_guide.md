# references/example_guide.md

本目录存放技能运行时可加载的参考资料（references），Harness 按需读取，不会一次性全部注入上下文。

## 何时使用 references

- 详细 API 文档、字段说明
- 数据库表结构、数据字典
- 长流程操作手册
- 领域知识、规范文档

## 使用约定

1. 单个文件建议不超过 1000 行；超长内容拆分并在 `SKILL.md` 中给出检索指引。
2. 文件首行写标题，便于检索定位。
3. 避免与 `SKILL.md` 内容重复。

## 检索指引示例

```bash
grep -n "endpoint" references/api_guide.md
grep -n "error" references/troubleshooting.md
```

## 本示例内容

本文件用于验证 `arctl pull skill myskill` 能拉取到完整的 `references/` 子目录。
