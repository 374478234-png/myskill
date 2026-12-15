# myskill

一个完整的 AgentRegistry Skill 示例包，用于验证：

- `skill.yaml` 元数据可注册到 registry（`arctl apply`）
- registry 中可查询（`arctl get skill myskill`）
- `arctl pull skill myskill <dir>` 能拉取**完整目录包**（SKILL.md、skill.yaml、LICENSE.txt、assets/、references/、scripts/）

## 目录结构

```
myskill/
├── SKILL.md          【核心】技能主定义：frontmatter + 能力说明、工具描述、指令
├── skill.yaml        Skill 在 AgentRegistry 里的 CR 资源 yaml（catalog 元数据）
├── README.md         仓库说明
├── LICENSE.txt       许可证
├── assets/           图片、附件、静态文件
├── references/       参考文档、资料
└── scripts/          配套脚本、示例代码
```

## 使用

```bash
# 1. 注册到 registry
arctl apply -f skill.yaml

# 2. 查询
arctl get skills
arctl get skill myskill

# 3. 拉取完整包
arctl pull skill myskill ./myskill
```

## 说明

`arctl pull` 依据 `spec.source.repository.url` 克隆仓库，拉取后会移除 `.git`，只保留工作区文件，因此目录结构需与 `SKILL.md` 中描述一致。
