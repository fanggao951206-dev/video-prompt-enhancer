"""
阶段 2: 7 维补全引擎

为每个缺失维度从知识库中选择最佳补全内容。
"""

# 7 维补全知识库
DIMENSION_LIBRARY = {
    "camera": {
        "shot_types": {
            "close_up": {"en": "Close-up shot", "zh": "特写镜头"},
            "medium": {"en": "Medium shot", "zh": "中景镜头"},
            "wide": {"en": "Wide shot", "zh": "全景镜头"},
            "long": {"en": "Long shot", "zh": "远景镜头"},
            "low_angle": {"en": "Low angle shot", "zh": "低角度镜头"},
            "pov": {"en": "POV shot", "zh": "主观视角"},
        },
        "movements": {
            "dolly_in": {"en": "slow dolly in", "zh": "缓慢推镜"},
            "tracking": {"en": "tracking shot", "zh": "跟拍镜头"},
            "orbit": {"en": "gentle orbit", "zh": "缓慢环绕"},
            "crane_up": {"en": "crane up", "zh": "升降镜头"},
            "steady_tracking": {"en": "smooth steadicam tracking", "zh": "稳定器跟拍"},
        },
    },
    "lighting": {
        "golden_hour": {"en": "golden hour lighting", "zh": "黄金时刻光影"},
        "blue_hour": {"en": "blue hour lighting", "zh": "蓝色时刻光影"},
        "soft": {"en": "soft diffused lighting", "zh": "柔和漫射光"},
        "neon": {"en": "neon glow lighting", "zh": "霓虹灯光"},
        "volumetric": {"en": "volumetric fog with god rays", "zh": "体积光丁达尔效应"},
        "backlight": {"en": "backlight with warm rim light", "zh": "逆光轮廓光"},
        "studio": {"en": "three-point studio lighting", "zh": "三点影棚布光"},
        "moonlight": {"en": "moonlight illumination", "zh": "月光照明"},
    },
    "color_grade": {
        "teal_orange": {"en": "teal and orange color grading", "zh": "青橙对比调色"},
        "warm": {"en": "warm tones", "zh": "暖色调"},
        "cool": {"en": "cool tones", "zh": "冷色调"},
        "desaturated": {"en": "desaturated moody tones", "zh": "低饱和忧郁色调"},
        "high_sat": {"en": "highly saturated vibrant colors", "zh": "高饱和鲜艳色彩"},
        "sepia": {"en": "sepia vintage tone", "zh": "怀旧棕褐色调"},
        "monochrome": {"en": "monochrome black and white", "zh": "黑白单色"},
    },
    "mood": {
        "serene": {"en": "serene and peaceful", "zh": "宁静平和"},
        "tense": {"en": "tense and dramatic", "zh": "紧张戏剧性"},
        "joyful": {"en": "joyful and free", "zh": "欢乐自由"},
        "mysterious": {"en": "mysterious and atmospheric", "zh": "神秘氛围感"},
        "epic": {"en": "epic and grand", "zh": "宏大壮阔"},
        "romantic": {"en": "romantic and warm", "zh": "浪漫温暖"},
        "melancholic": {"en": "melancholic and contemplative", "zh": "忧郁沉思"},
        "nostalgic": {"en": "nostalgic and intimate", "zh": "怀旧亲密"},
    },
    "quality": {
        "default": "4K cinematic quality, realistic physics, natural motion",
        "high": "8K resolution, cinematic masterpiece, professional cinematography, realistic physics",
        "artistic": "artistic quality, hand-crafted texture, painterly detail",
    },
}


class DimensionCompleter:
    """7 维补全引擎 — 为缺失维度选择最佳补全"""

    def complete(self, parsed: dict) -> dict:
        """
        基于解析结果和情绪推断，补全所有缺失维度

        Args:
            parsed: InputParser 的输出

        Returns:
            dict: 补全后的完整维度数据
        """
        mood = parsed.get("mood") or "serene"  # 默认宁静
        filled_dimensions = []

        # 情绪 → 灯光映射
        mood_lighting_map = {
            "serene": "golden_hour",
            "joyful": "soft",
            "tense": "backlight",
            "mysterious": "blue_hour",
            "epic": "volumetric",
            "romantic": "golden_hour",
            "melancholic": "blue_hour",
            "nostalgic": "soft",
        }

        # 情绪 → 色调映射
        mood_color_map = {
            "serene": "warm",
            "joyful": "high_sat",
            "tense": "desaturated",
            "mysterious": "cool",
            "epic": "teal_orange",
            "romantic": "warm",
            "melancholic": "cool",
            "nostalgic": "sepia",
        }

        completed = {
            **parsed,
            "filled_dimensions": filled_dimensions,
        }

        # 补全运镜
        if "camera" in parsed["missing_dimensions"]:
            completed["camera"] = {
                "shot_type": "medium",
                "movement": "tracking",
            }
            filled_dimensions.append("camera")

        # 补全灯光
        if "lighting" in parsed["missing_dimensions"]:
            lighting_key = mood_lighting_map.get(mood, "golden_hour")
            completed["lighting"] = DIMENSION_LIBRARY["lighting"][lighting_key]
            filled_dimensions.append("lighting")

        # 补全色调
        if "color_grade" in parsed["missing_dimensions"]:
            color_key = mood_color_map.get(mood, "warm")
            completed["color_grade"] = DIMENSION_LIBRARY["color_grade"][color_key]
            filled_dimensions.append("color_grade")

        # 补全画质
        if "quality" in parsed["missing_dimensions"]:
            completed["quality"] = DIMENSION_LIBRARY["quality"]["default"]
            filled_dimensions.append("quality")

        return completed
