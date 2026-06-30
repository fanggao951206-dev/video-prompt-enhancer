"""
Video Prompt Enhancer Pipeline
将用户简单的视频提示词转化为各视频模型专属的高质量提示词
"""

from .parser import InputParser
from .completer import DimensionCompleter
from .styler import StylePackManager
from .adapter import ModelAdapterManager
from .validator import OutputValidator

SUPPORTED_MODELS = ["seedance", "kling", "veo"]
SUPPORTED_STYLES = [
    "cinematic", "pixar3d", "anime", "cyberpunk",
    "ink_wash", "vintage", "commercial", "scifi", "director"
]


class VideoPromptEnhancer:
    """视频提示词增强管线 — 5 阶段流水线"""

    def __init__(self):
        self.parser = InputParser()
        self.completer = DimensionCompleter()
        self.styler = StylePackManager()
        self.adapter_manager = ModelAdapterManager()
        self.validator = OutputValidator()

    def enhance(
        self,
        user_input: str,
        target_model: str = "kling",
        style_packs: list[str] | None = None,
    ) -> dict:
        """
        增强单个模型的提示词

        Args:
            user_input: 用户简单输入，如 "一只猫在跑"
            target_model: 目标模型，支持 seedance / kling / veo
            style_packs: 风格封包列表，如 ["cinematic"]

        Returns:
            dict: {
                "target_model": str,
                "enhanced_prompt": str,
                "metadata": {
                    "source_input": str,
                    "style_packs_applied": list,
                    "dimensions_filled": list,
                    "word_count": int,
                    "language": str,
                    "validation": str,
                    "validation_details": str,
                }
            }
        """
        if target_model not in SUPPORTED_MODELS:
            raise ValueError(
                f"不支持的模型 '{target_model}'，支持的模型: {SUPPORTED_MODELS}"
            )

        if style_packs:
            for style in style_packs:
                if style not in SUPPORTED_STYLES:
                    raise ValueError(
                        f"不支持的风格 '{style}'，支持的风格: {SUPPORTED_STYLES}"
                    )

        # 阶段 1: 解析用户输入
        parsed = self.parser.parse(user_input)

        # 阶段 2: 7 维补全
        completed = self.completer.complete(parsed)

        # 阶段 3: 风格叠加
        if style_packs:
            conflicts = self.styler.detect_conflicts(style_packs)
            if conflicts:
                raise ValueError(
                    f"风格冲突: {conflicts}。请移除冲突的风格封包后重试。"
                )
            completed = self.styler.apply(completed, style_packs)

        # 阶段 4: 模型适配
        adapter = self.adapter_manager.get_adapter(target_model)
        enhanced = adapter.adapt(completed)

        # 阶段 5: 输出验证
        validation = self.validator.validate(enhanced, target_model)
        if not validation["passed"]:
            # 自动修复
            enhanced = self.validator.auto_fix(enhanced, target_model)
            validation = self.validator.validate(enhanced, target_model)

        return {
            "target_model": target_model,
            "enhanced_prompt": enhanced,
            "metadata": {
                "source_input": user_input,
                "style_packs_applied": style_packs or [],
                "dimensions_filled": completed.get("filled_dimensions", []),
                "word_count": len(enhanced.split()),
                "language": adapter.language,
                "validation": "PASSED" if validation["passed"] else "FAILED",
                "validation_details": validation.get("details", ""),
            },
        }

    def enhance_all(
        self,
        user_input: str,
        style_packs: list[str] | None = None,
    ) -> dict[str, dict]:
        """
        批量增强所有模型的提示词

        Returns:
            dict: { model_name: enhance_result }
        """
        results = {}
        for model in SUPPORTED_MODELS:
            results[model] = self.enhance(
                user_input=user_input,
                target_model=model,
                style_packs=style_packs,
            )
        return results
