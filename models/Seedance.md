# Seedance 2.0 — Model Adapter

> 字节跳动/即梦 (Jimeng) 出品视频生成模型

## 模型档案

| 属性 | 值 |
|------|-----|
| 厂商 | ByteDance / Jimeng (即梦) |
| 最佳语言 | 英文（最稳定）> 中文 |
| 最大长度 | 50-120 words（英文）/ 100-200 字符（中文） |
| Negative Prompt | **不支持**（写了会干扰生成） |
| 最长时长 | 15 秒 |
| 独有特性 | @引用系统（图片/视频/音频/角色） |

## 提示词结构

### S-A-C-S-C 公式

```
Subject（主体）+ Action（动作）+ Camera（运镜）+ Style（风格）+ Constraints（约束）
```

### 万能模板

```
{shot_type} of {subject_description} {action_description}, {camera_movement} at {speed}, {scene_description}. {lighting_style}, {style_keywords}, {mood_atmosphere}. {quality_tags}. {physics_constraints}
```

## Seedance 专属规则

### 必须遵守

1. **动作必须写慢、写连续** — "slowly turning around", "gently raising hand", "lightly stepping forward"
2. **运镜必须写稳** — "slow dolly in", "smooth tracking", "gentle orbit", "steady crane up"
3. **末尾必须加物理约束** — "realistic physics", "natural motion", "fluid dynamics"
4. **具体优于模糊** — "Wes Anderson style" 远优于 "好看"

### 绝对禁止

1. **跳舞** — 必然穿模变形
2. **跑步（高速）** — 用 "trotting" 或 "jogging slowly" 替代
3. **高速运动** — 用 "slow motion" 替代
4. **复杂互动** — 打架、握手、拥抱等容易穿模
5. **大幅度扭曲** — 身体变形
6. **主观模糊词** — "好看"、"很美"、"很酷" 完全无效
7. **Negative Prompt** — 不支持，写了反而干扰

### @引用系统语法

| 引用类型 | 语法 |
|---------|------|
| 图片引用 | `@图片-1 as first frame` |
| 视频运镜参考 | `@视频-1 camera movement reference` |
| 音频同步 | `@音频1 rhythm reference` |
| 角色一致性 | `@角色名 consistently` |

## 推荐工作流

1. 先生成 5-6 秒版本调参
2. 确认效果满意后拉长到 10-15 秒
3. 使用 @引用系统保持角色/场景一致性
4. 运镜参数从小到大调试（先 30%，再 50%，再 70%）

## 提示词示例

### 好的提示词

```
Medium shot of a young woman in a white linen dress slowly turning around to face the camera, gentle smile, wind gently blowing her hair. Slow dolly in at medium speed, golden hour lighting on a quiet beach. Cinematic style, warm tones, serene atmosphere. 4K cinematic quality, realistic physics, natural motion.
```

### 坏的提示词

```
A beautiful girl dancing on a beach, very pretty, cool vibes, running fast, amazing camera movement.
```

## 权重排序

1. **主体 & 角色一致性** — 决定 80% 成败
2. **镜头 & 运镜** — Seedance 对运镜术语识别极强
3. **物理 & 动态真实感** — 必须加 realistic physics
4. **光影/材质/氛围** — 越具体越好
5. **音频同步** — 原生强项（如需要）
6. **长度控制** — 先短后长
