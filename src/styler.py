"""
阶段 3: 风格封包系统

管理 9 种预置风格模板，支持叠加和冲突检测。
"""

from dataclasses import dataclass, field


@dataclass
class StylePack:
    """风格封包"""
    name: str
    keywords_en: list[str]
    keywords_zh: list[str]
    camera_modifiers: list[str]
    lighting_modifiers: list[str]
    color_grade: list[str]
    quality_tags: list[str]
    best_models: list[str]
    conflict_with: list[str] = field(default_factory=list)


# 9 种风格封包定义
STYLE_PACKS = {
    "cinematic": StylePack(
        name="Cinematic Realism",
        keywords_en=["cinematic", "film-like", "photorealistic", "anamorphic lens"],
        keywords_zh=["电影画面", "写实", "变形镜头"],
        camera_modifiers=["slow dolly in", "tracking shot", "steadicam"],
        lighting_modifiers=["golden hour", "practical lighting", "three-point"],
        color_grade=["teal and orange", "warm cinematic tones"],
        quality_tags=["4K", "cinematic quality", "ARRI Alexa Mini LF", "film grain"],
        best_models=["seedance", "kling", "veo"],
        conflict_with=["pixar3d", "anime", "ink_wash"],
    ),
    "pixar3d": StylePack(
        name="Pixar 3D",
        keywords_en=["Pixar style", "3D animation", "stylized rendering", "vibrant colors"],
        keywords_zh=["皮克斯风格", "3D动画", "鲜艳色彩"],
        camera_modifiers=["orbit", "slow dolly", "medium shot"],
        lighting_modifiers=["soft diffused", "warm studio"],
        color_grade=["high saturation", "pastel accents", "vibrant primary"],
        quality_tags=["octane render", "unreal engine 5", "8K"],
        best_models=["veo", "seedance"],
        conflict_with=["cinematic", "ink_wash", "vintage", "scifi"],
    ),
    "anime": StylePack(
        name="Japanese Anime",
        keywords_en=["anime style", "cel-shaded", "Japanese animation", "dynamic composition"],
        keywords_zh=["日本动漫风格", "赛璐璐着色", "动态构图"],
        camera_modifiers=["dynamic angle", "dutch angle", "whip pan"],
        lighting_modifiers=["high contrast", "rim light", "backlight"],
        color_grade=["high saturation", "vivid colors", "bold outlines"],
        quality_tags=["high detail", "sharp cel lines", "clean render"],
        best_models=["seedance", "veo"],
        conflict_with=["cinematic", "pixar3d", "ink_wash", "vintage"],
    ),
    "cyberpunk": StylePack(
        name="Cyberpunk",
        keywords_en=["cyberpunk", "neon-lit", "futuristic city", "rain-slicked streets"],
        keywords_zh=["赛博朋克", "霓虹灯", "未来城市", "雨后街道"],
        camera_modifiers=["FPV drone", "tracking shot", "low angle"],
        lighting_modifiers=["neon glow", "volumetric fog"],
        color_grade=["neon pink + cyan", "electric blue", "high saturation"],
        quality_tags=["ray tracing", "4K", "volumetric lighting", "CGI quality"],
        best_models=["veo", "seedance"],
        conflict_with=["ink_wash", "vintage"],
    ),
    "ink_wash": StylePack(
        name="Ink Wash Chinese",
        keywords_en=["Chinese ink wash painting", "flowing ink", "rice paper texture", "traditional art"],
        keywords_zh=["中国水墨画", "流动墨迹", "宣纸纹理", "传统艺术"],
        camera_modifiers=["slow pan", "crane up", "wide shot"],
        lighting_modifiers=["soft diffused", "minimal contrast"],
        color_grade=["monochrome", "desaturated", "minimal color"],
        quality_tags=["artistic", "hand-painted texture", "visible brush strokes"],
        best_models=["kling"],
        conflict_with=["cyberpunk", "scifi", "pixar3d", "cinematic", "anime"],
    ),
    "vintage": StylePack(
        name="Vintage Film",
        keywords_en=["vintage film", "1970s aesthetic", "film grain", "analog"],
        keywords_zh=["复古胶片", "70年代美学", "胶片颗粒", "模拟"],
        camera_modifiers=["handheld", "slow tracking"],
        lighting_modifiers=["warm practical", "tungsten"],
        color_grade=["sepia", "desaturated warm", "faded"],
        quality_tags=["35mm film grain", "Super 8 aesthetic", "analog texture"],
        best_models=["kling", "veo"],
        conflict_with=["cyberpunk", "scifi", "pixar3d", "ink_wash"],
    ),
    "commercial": StylePack(
        name="Commercial Advertising",
        keywords_en=["commercial video", "product showcase", "clean aesthetic", "professional"],
        keywords_zh=["商业广告", "产品展示", "干净美学", "专业"],
        camera_modifiers=["orbit", "macro", "slow dolly in"],
        lighting_modifiers=["studio three-point", "soft diffused", "rim light"],
        color_grade=["clean", "slightly warm", "premium feel"],
        quality_tags=["4K", "sharp focus", "professional cinematography"],
        best_models=["veo", "seedance"],
        conflict_with=["ink_wash", "vintage", "anime"],
    ),
    "scifi": StylePack(
        name="Sci-Fi",
        keywords_en=["science fiction", "futuristic", "holographic displays", "advanced technology"],
        keywords_zh=["科幻", "未来感", "全息显示", "先进科技"],
        camera_modifiers=["FPV drone", "crane up", "orbit"],
        lighting_modifiers=["volumetric", "neon", "backlight"],
        color_grade=["cool tones", "high saturation", "teal + blue"],
        quality_tags=["cinematic", "4K", "CGI quality", "ray tracing"],
        best_models=["veo", "seedance"],
        conflict_with=["ink_wash", "vintage"],
    ),
    "director": StylePack(
        name="Director Style",
        keywords_en=[],  # 动态根据选择的导演添加
        keywords_zh=[],
        camera_modifiers=[],  # 动态
        lighting_modifiers=[],  # 动态
        color_grade=[],
        quality_tags=[],
        best_models=["seedance", "kling", "veo"],
        conflict_with=[],  # 与所有风格兼容
    ),
}


class StylePackManager:
    """风格封包管理器"""

    def detect_conflicts(self, style_names: list[str]) -> list[str] | None:
        """
        检测风格冲突

        Args:
            style_names: 要叠加的风格列表

        Returns:
            list[str] | None: 冲突描述列表，无冲突返回 None
        """
        conflicts = []
        for i, name_a in enumerate(style_names):
            if name_a not in STYLE_PACKS:
                continue
            pack_a = STYLE_PACKS[name_a]
            for name_b in style_names[i + 1:]:
                if name_b in pack_a.conflict_with:
                    conflicts.append(f"'{pack_a.name}' 冲突 '{STYLE_PACKS[name_b].name}'")
        return conflicts if conflicts else None

    def apply(self, completed: dict, style_names: list[str]) -> dict:
        """
        将风格封包叠加到已完成维度上

        Args:
            completed: DimensionCompleter 的输出
            style_names: 要叠加的风格列表

        Returns:
            dict: 叠加风格后的数据
        """
        result = {**completed, "applied_styles": style_names}

        all_keywords_en = []
        all_keywords_zh = []
        all_quality_tags = []

        for name in style_names:
            if name not in STYLE_PACKS:
                continue
            pack = STYLE_PACKS[name]
            all_keywords_en.extend(pack.keywords_en)
            all_keywords_zh.extend(pack.keywords_zh)
            all_quality_tags.extend(pack.quality_tags)

        result["style_keywords_en"] = all_keywords_en
        result["style_keywords_zh"] = all_keywords_zh
        result["style_quality_tags"] = all_quality_tags

        return result
