"""
阶段 5: 输出验证器

自检最终提示词是否符合目标模型的约束。
"""

# Seedance 禁止词列表
SEEDANCE_FORBIDDEN = ["跳舞", "dancing", "跑步", "running", "高速", "high-speed", "剧烈", "剧烈"]
# 中文模糊词
VAGUE_TERMS_ZH = ["好看", "很美", "很酷", "漂亮"]
VAGUE_TERMS_EN = ["beautiful", "pretty", "cool", "nice"]


class OutputValidator:
    """输出验证器"""

    def validate(self, prompt: str, target_model: str) -> dict:
        """
        验证提示词是否符合目标模型约束

        Args:
            prompt: 增强后的提示词
            target_model: 目标模型名

        Returns:
            dict: {"passed": bool, "details": str}
        """
        issues = []

        if target_model == "seedance":
            # 检查长度
            word_count = len(prompt.split())
            if word_count > 120:
                issues.append(f"字数超限: {word_count}/120 words")

            # 检查禁止词
            for word in SEEDANCE_FORBIDDEN:
                if word in prompt:
                    issues.append(f"包含禁止词: '{word}'")

            # 检查是否有负面提示词
            negative_indicators = ["avoid", "don't", "no ", "not ", "without"]
            for indicator in negative_indicators:
                if indicator in prompt.lower():
                    issues.append(f"包含负面提示词 (Seedance 不支持): '{indicator}'")

        elif target_model == "kling":
            # 检查长度
            char_count = len(prompt)
            if char_count > 200:
                issues.append(f"字数超限: {char_count}/200 chars")

        elif target_model == "veo":
            # Veo 检查 JSON 格式（如果是 JSON）
            if prompt.strip().startswith("{"):
                import json
                try:
                    json.loads(prompt)
                except json.JSONDecodeError as e:
                    issues.append(f"JSON 格式错误: {e}")

        # 检查模糊词
        for word in VAGUE_TERMS_ZH + VAGUE_TERMS_EN:
            if word in prompt.lower():
                issues.append(f"包含模糊描述词: '{word}' (建议使用专业术语)")

        # 检查画质标签
        quality_terms = ["4K", "cinematic", "film grain", "realistic physics"]
        has_quality = any(term in prompt for term in quality_terms)
        if not has_quality and target_model != "veo":
            issues.append("缺少画质标签")

        if issues:
            return {"passed": False, "details": "; ".join(issues)}
        return {"passed": True, "details": "所有检查通过"}

    def auto_fix(self, prompt: str, target_model: str) -> str:
        """
        自动修复提示词问题

        Args:
            prompt: 原始提示词
            target_model: 目标模型

        Returns:
            str: 修复后的提示词
        """
        fixed = prompt

        # 替换禁止词
        replacements = {
            "跳舞": "轻柔旋转",
            "dancing": "gently spinning",
            "跑步": "缓缓行走",
            "running fast": "trotting slowly",
            "高速": "缓慢",
            "high-speed": "slow",
        }
        for old, new in replacements.items():
            fixed = fixed.replace(old, new)

        # 移除模糊词
        for word in VAGUE_TERMS_ZH + VAGUE_TERMS_EN:
            fixed = fixed.replace(word, "")

        # Seedance 移除负面提示词
        if target_model == "seedance":
            negative_phrases = [
                "avoid ", "don't ", "no ", "not ", "without ",
                "避免", "不要",
            ]
            for phrase in negative_phrases:
                fixed = fixed.replace(phrase, "")

        # 截断超长提示词
        if target_model == "seedance":
            words = fixed.split()
            if len(words) > 120:
                fixed = " ".join(words[:120])
        elif target_model == "kling":
            if len(fixed) > 200:
                fixed = fixed[:200]

        # 添加画质标签（如果没有）
        quality_terms = ["4K", "cinematic", "film grain", "realistic physics"]
        has_quality = any(term in fixed for term in quality_terms)
        if not has_quality and target_model != "veo":
            if target_model == "kling":
                fixed += "，4K电影画质。"
            else:
                fixed += " 4K cinematic quality, realistic physics."

        return fixed.strip()
