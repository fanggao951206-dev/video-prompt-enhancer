"""
批量示例：一次性为所有模型生成增强提示词
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.pipeline import VideoPromptEnhancer


def main():
    enhancer = VideoPromptEnhancer()

    # 批量为所有模型增强
    print("=" * 60)
    print("批量增强: '一只猫在跑' → 所有模型 + 电影写实风格")
    print("=" * 60)

    results = enhancer.enhance_all(
        user_input="一只猫在跑",
        style_packs=["cinematic"],
    )

    for model_name, result in results.items():
        print(f"\n{'─' * 40}")
        print(f"模型: {result['metadata']['target_model'].upper()}")
        print(f"语言: {result['metadata']['language']}")
        print(f"字数: {result['metadata']['word_count']}")
        print(f"验证: {result['metadata']['validation']}")
        print(f"\n提示词:")
        print(result["enhanced_prompt"])

    # 风格对比示例
    print("\n\n" + "=" * 60)
    print("风格对比: '城市夜景' → 可灵 + 3 种风格")
    print("=" * 60)

    styles_to_compare = ["cinematic", "cyberpunk", "ink_wash"]

    # 检查冲突
    from src.styler import StylePackManager
    styler = StylePackManager()
    conflicts = styler.detect_conflicts(styles_to_compare)
    if conflicts:
        print(f"注意: {conflicts}")
        print("将跳过冲突的风格组合，逐个测试：")
        styles_to_compare = ["cinematic", "cyberpunk", "vintage"]

    for style in styles_to_compare:
        print(f"\n{'─' * 40}")
        print(f"风格: {style.upper()}")
        result = enhancer.enhance(
            user_input="城市夜景",
            target_model="kling",
            style_packs=[style],
        )
        print(result["enhanced_prompt"])


if __name__ == "__main__":
    main()
