# Video Prompt Enhancer

> 将用户简单的视频提示词转化为各视频模型专属的高质量提示词，让生成效果超出预期。

## 核心问题

用户输入简单提示词（如"一只猫在跑"）给视频模型时，生成内容 **90% 不及预期**。根本原因：用户给的"信息量"远低于模型所需的"信息量"。

## 解决方案

借鉴 Claude Design System Prompt 的设计哲学，构建一个 **提示词增强管线**：

1. **解析用户意图** — 将模糊输入解析为结构化创作意图
2. **补全缺失维度** — 自动补足主体、动作、环境、运镜、风格、光影、画质 7 大维度
3. **叠加风格封包** — 预置 9 种风格模板，按需叠加
4. **适配模型偏好** — 针对 Seedance / 可灵 / Veo 三大模型输出不同格式的提示词
5. **验证输出质量** — 自检提示词完整性和模型兼容性

## 项目结构

```
video-prompt-enhancer/
├── SYSTEM_PROMPT.md          # 主 System Prompt（核心，~2000行）
├── README.md                 # 本文件
├── requirements.txt          # Python 依赖
├── src/
│   ├── __init__.py
│   ├── pipeline.py           # 5 阶段管线核心实现
│   ├── parser.py             # 阶段1: 用户输入解析
│   ├── completer.py          # 阶段2: 7 维补全引擎
│   ├── styler.py             # 阶段3: 风格封包系统
│   ├── adapter.py            # 阶段4: 模型适配器
│   └── validator.py          # 阶段5: 输出验证器
├── models/
│   ├── Seedance.md           # Seedance 模型适配 System Prompt
│   ├── Kling.md              # 可灵 模型适配 System Prompt
│   └── Veo.md                # Google Veo 模型适配 System Prompt
├── styles/
│   ├── cinematic.md          # 电影写实风格
│   ├── pixar3d.md            # 皮克斯 3D 风格
│   ├── anime.md              # 日系动漫风格
│   ├── cyberpunk.md          # 赛博朋克风格
│   ├── ink_wash.md           # 水墨国风风格
│   ├── vintage.md            # 胶片复古风格
│   ├── commercial.md         # 商业广告风格
│   ├── scifi.md              # 科幻风格
│   └── director.md           # 导演风格模板
├── examples/
│   ├── example_simple.py     # 简单示例
│   └── example_batch.py      # 批量示例
└── tests/
    └── test_pipeline.py      # 单元测试
```

## 快速开始

```python
from src.pipeline import VideoPromptEnhancer

enhancer = VideoPromptEnhancer()

# 单模型增强
result = enhancer.enhance(
    user_input="一只猫在跑",
    target_model="kling",       # seedance / kling / veo
    style_packs=["cinematic"]   # 可选：叠加风格
)
print(result["enhanced_prompt"])

# 多模型批量增强
results = enhancer.enhance_all(
    user_input="一只猫在跑",
    style_packs=["cinematic"]
)
for model, prompt in results.items():
    print(f"[{model}] {prompt}")
```

## 覆盖模型

| 模型 | 厂商 | 最佳语言 | 字数建议 | Negative Prompt |
|------|------|---------|---------|----------------|
| Seedance 2.0 | 字节跳动/即梦 | 英文 > 中文 | 50-120 words | 不支持 |
| 可灵 Kling | 快手 | 中文 = 英文 | 100-200 字 | 支持 |
| Google Veo 3 | Google DeepMind | 英文 > 其他 | 简洁精炼 | 支持（prohibited_elements） |

## 设计哲学映射

本项目的设计哲学直接映射自 Claude Design System Prompt：

| Claude Design 哲学 | 本项目对应 |
|-------------------|-----------|
| 精确的角色边界定义 | 明确解析器/补全器/适配器的职责边界 |
| 标准化 6 步工作流 | 5 阶段管线流程 |
| DC 模板组件架构 | 风格封包 + 模型适配器 |
| Anti-pattern 列表 | 避坑词库 + 冲突检测 |
| Snip 上下文管理 | 提示词长度裁剪 |
| Verifier 驱动质量 | 输出验证器 |
| 3 级 Skill 加载 | 风格/模型/维度 3 层知识库 |

## License

MIT
