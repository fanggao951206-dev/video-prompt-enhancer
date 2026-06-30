# Google Veo — Model Adapter

> Google DeepMind 出品视频生成模型系列（Veo / Veo 2 / Veo 3）

## 模型档案

| 属性 | 值 |
|------|-----|
| 厂商 | Google DeepMind |
| 最佳语言 | 英文（原生）> 其他多语种 |
| 最大长度 | 简洁精炼，无严格字数上限 |
| Negative Prompt | 支持（via `prohibited_elements`） |
| 最长时长 | 8 秒/clip（Veo 3 最高约 60 秒） |
| 独有特性 | JSON Schema 结构化 Prompt、原生音频、唇形同步 |

## 提示词结构

### JSON Schema 格式（推荐 — 精确控制）

```json
{
  "shot": {
    "composition": "{shot_type}, {lens}, {depth_of_field}",
    "camera_motion": "{camera_movement} at {speed}",
    "frame_rate": "24fps",
    "film_grain": 0.05
  },
  "subject": {
    "description": "{subject_description}",
    "wardrobe": "{clothing_description}"
  },
  "scene": {
    "location": "{environment_description}",
    "time_of_day": "{time_of_day}",
    "environment": "{weather, atmosphere}"
  },
  "visual_details": {
    "action": "{action_description}",
    "props": "{relevant_objects}"
  },
  "cinematography": {
    "lighting": "{lighting_setup}",
    "tone": "{color_grade_and_mood}"
  },
  "audio": {
    "ambient": "{ambient_sound_description}",
    "voice": {
      "tone": "{voice_tone}",
      "style": "{speaking_style}"
    }
  },
  "dialogue": {
    "character": "{character_name}",
    "line": "{spoken_line}",
    "subtitles": false
  },
  "visual_rules": {
    "prohibited_elements": ["text overlays", "watermarks"]
  }
}
```

### 自然语言格式（简化版）

```
{shot_type}, {lens} lens, {camera_motion}. {subject} {action} in {environment}. {lighting}, {style}, {mood}. {quality}, shot on {camera_model}.
```

## Veo 专属规则

### 必须遵守

1. **优先使用 JSON Schema** — 结构化格式提供最精确的控制
2. **使用专业影视术语** — "ARRI Alexa Mini LF, 50mm lens", "24fps"
3. **指定帧率** — 24fps（电影感）/ 30fps（Vlog 感）/ 60fps（流畅）
4. **prohibited_elements 替代负面提示词** — 列出不需要的元素
5. **保持简洁** — 过多描述可能被忽略

### Veo 3 独有能力

| 能力 | Prompt 用法 |
|------|-------------|
| 原生音频生成 | 在 `audio` 中写明 ambient, voice tone, style |
| 唇形同步 | 设定 `mouth_shape_intensity` (0-1) |
| 眼神控制 | 设定 `eye_contact_ratio` (0-1) |
| 物理真实感 | 写明 realistic physics, natural motion |
| 精确运动控制 | 用 JSON 数值化描述运镜距离、速度 |
| 多语种对白 | 支持 Hebrew, Spanish, Chinese 等多语言台词 |

## 推荐影视术语

### 镜头器材

| 术语 | 效果 |
|------|------|
| ARRI Alexa Mini LF | 电影级质感，暖色调 |
| RED V-Raptor | 锐利，高动态范围 |
| Sony Venice 2 | 自然色彩，柔和 |
| 35mm lens | 自然视角 |
| 50mm lens | 人像标准 |
| 85mm lens | 压缩透视，优美散景 |
| 24mm wide angle | 广角戏剧感 |

### 色彩调级参考

| 色彩风格 | 描述 |
|---------|------|
| Teal & Orange | 好莱坞经典 |
| Desaturated Moody | 暗调纪实 |
| Hyper-saturated Neon-tropic | 赛博朋克 |
| Warm Analog Film | 复古温暖 |
| Cool Blue Moonlight | 冷调月光 |

## 提示词示例

### 好的提示词（JSON）

```json
{
  "shot": {
    "composition": "medium close-up, 85mm lens, shallow depth of field",
    "camera_motion": "slow dolly in",
    "frame_rate": "24fps"
  },
  "subject": {
    "description": "a young woman with flowing auburn hair",
    "wardrobe": "cream cashmere sweater"
  },
  "scene": {
    "location": "cobblestone street cafe in Paris",
    "time_of_day": "late afternoon golden hour",
    "environment": "warm autumn light, falling leaves"
  },
  "visual_details": {
    "action": "slowly sipping espresso, looking up with a gentle smile",
    "props": "small espresso cup, worn leather journal"
  },
  "cinematography": {
    "lighting": "golden hour backlight with warm rim light",
    "tone": "warm analog film, slightly desaturated"
  },
  "visual_rules": {
    "prohibited_elements": ["text overlays", "watermarks"]
  }
}
```

### 好的提示词（自然语言）

```
Medium close-up, 85mm lens, shallow depth of field, slow dolly in. A young woman in a cream cashmere sweater slowly sipping espresso at a Parisian cafe, golden hour backlight. Warm analog film tone, slightly desaturated. 4K cinematic quality, shot on ARRI Alexa Mini LF.
```
