---
name: myskill
description: 演示用技能，展示如何把 skill 以 git 仓库形式注册到 AgentRegistry 并支持 arctl pull。当需要验证 registry 的 skill 发现、拉取与版本（tag）机制时使用。
---

# myskill

一个最小可用的 AgentRegistry Skill 示例，用于演示：

- `skill.yaml` 元数据注册（`apiVersion: ar.dev/v1alpha1`, `kind: Skill`）
- `spec.source.repository.url` 指向 git 仓库，使 `arctl pull skill myskill` 可正常 clone
- git tag 与 registry tag 的对应关系（`v1.0.0` ↔ `latest`）

## 使用方式

### 1. 注册到 registry

```bash
arctl apply -f skill.yaml
```

### 2. 校验注册结果

```bash
arctl get skills
arctl get skill myskill
```

### 3. 拉取 skill 内容

```bash
arctl pull skill myskill ./_pulled/myskill
```

拉取成功后目录中应包含 `SKILL.md` 与 `skill.yaml`。

### 4. 发布新版本

```bash
git tag v1.0.1
git push origin --tags
arctl apply -f skill.yaml   # 更新 registry 记录
```

## 目录结构
