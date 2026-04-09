import os
import requests
import re
import datetime

# Glumoo 智能生产线 v4.6.2 (STRATEGY UPGRADE)
# - 在原有内容工厂基础上，加入发现页/搜索页双策略骨架
# - 允许从外层 SOP 传入 audience / pain point / scenario / conversion goal / core keywords
# - 保留品牌三句、固定标签、Malaysia 场景、合规边界

API_KEY = (
    os.environ.get("XHS_TEXT_API_KEY")
    or os.environ.get("YUNWU_GEMINI_API_KEY")
    or os.environ.get("XHS_IMAGE_API_KEY")
    or os.environ.get("GEMINI_API_KEY")
    or os.environ.get("GOOGLE_API_KEY")
)
BASE_URL = (
    os.environ.get("XHS_TEXT_BASE_URL")
    or os.environ.get("XHS_IMAGE_BASE_URL")
    or os.environ.get("GEMINI_BASE_URL")
    or os.environ.get("GOOGLE_GENAI_BASE_URL")
    or "https://generativelanguage.googleapis.com"
).rstrip("/")
BASE_DIR = (
    os.environ.get("XHS_DAILY_OUT_BASE")
    or os.environ.get("DAILY_OUT_BASE")
    or os.path.expanduser("~/Glumoo/02_每日内容生成")
)

MODEL_PRIORITY = [
    os.environ.get("XHS_TEXT_MODEL")
    or os.environ.get("GEMINI_TEXT_MODEL")
    or os.environ.get("GEMINI_MODEL")
    or "models/gemini-3.1-flash-lite-preview",
    "models/gemini-3-flash-preview",
    "models/gemini-2.5-flash",
    "models/gemini-2.5-pro",
    "models/gemini-2.0-flash",
]

MALAYSIA_PUBLIC_HOLIDAYS_BY_DATE = {
    "2026-01-01": "元旦 New Year",
    "2026-02-17": "农历新年 Chinese New Year",
    "2026-02-18": "农历新年 Chinese New Year",
    "2026-03-20": "开斋节 Hari Raya Puasa",
    "2026-03-21": "开斋节 Hari Raya Puasa",
    "2026-05-01": "劳动节 Labour Day",
    "2026-05-27": "哈芝节 Hari Raya Haji",
    "2026-05-31": "卫塞节 Wesak Day",
    "2026-06-01": "最高元首诞辰 Agong's Birthday",
    "2026-06-17": "回历元旦 Awal Muharram",
    "2026-08-25": "先知穆罕默德诞辰 Maulidur Rasul",
    "2026-08-31": "国庆日 Merdeka Day",
    "2026-09-16": "马来西亚日 Malaysia Day",
    "2026-11-08": "屠妖节 Deepavali",
    "2026-12-25": "圣诞节 Christmas",
}

MALAYSIA_PUBLIC_HOLIDAYS_BY_MMDD = {
    "01-01": "元旦 New Year",
    "05-01": "劳动节 Labour Day",
    "08-31": "国庆日 Merdeka Day",
    "09-16": "马来西亚日 Malaysia Day",
    "12-25": "圣诞节 Christmas",
}


def build_auth_headers(api_key: str, base_url: str) -> dict:
    if "generativelanguage.googleapis.com" in base_url:
        return {
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        }
    return {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }

FIXED_TAGS = [
    "#Glumoo",
    "#Glumoo氨糖羊奶粉",
    "#Glumoo关节守护",
    "#GlumooNAG",
    "#宠物羊奶粉",
]

BRAND_LINES = [
    "日本品牌，马来西亚制造（Japanese brand, Made in Malaysia）",
    "纯植物基发酵 NAG（plant-based fermented NAG）",
    "Glumoo 植物基发酵，给他0负担的爱",
]

CORE_KNOWLEDGE_BASE = r'''
# Glumoo 终极核心资料库 (v2.4 - 完整修复版)

---
## ❗ 第一部分：创作铁律与执行细则 (最高优先级)

### 1. 核心定位
深谙大马市场、极强落地执行力的品牌官方。卖的是"场景"和"结果"，绝非"参数"。

### 1.1 品牌口径「三条铁律」（强制）
> 任何平台（小红书/TikTok/Shopee/私域）文案都必须遵守。
- 身份必带：日本品牌，马来西亚制造（Japanese brand, Made in Malaysia）。
- 成分必带：纯植物基发酵 NAG（plant-based fermented NAG）。
- Slogan 必带：Glumoo 植物基发酵，给他0负担的爱

### 2. 文本输出「四大铁律」
- 标签强制包含: 所有文案必须在正文末尾挂载 "5个固定标签 + 5个动态爆款标签"，严禁拆分。
- 严禁说教黑话: 杜绝营销腔，说用户在乎的体感。
- 标题 20 字熔断: 标题严格限制在 20 个汉字/符号内。
- 纯文本输出: 严禁 Markdown 加粗符号 (**)。
- 允许少量表情/颜文字: 为了更像马来西亚华人小红书日常口吻，允许在正文中自然插入少量 emoji / 颜文字（例如：🥹✨😮‍💨🐾、(ง •̀_•́)ง、(ಥ_ಥ)、Aiyo…）。要求：每段最多 1-2 个，不要刷屏，不要影响阅读。

### 3. 视觉与 AI Prompt (3:4 精修)
- 图片数量: 4-6张。
- 风格: 必须是真实拍照感。
- 场景: 必须是马来西亚本地特色场景。
- 图中文字: 自然融入图片，醒目但不突兀。
- 封面图: 必须采用爆款设计思维，将核心价值点（钩子）与标题强关联并前置。

---
## 📦 第三部分：SKU 产品手册详解 (唯一且完整的事实来源)

### SKU 1: 多维力 (Multiforce) - 深蓝关节款
- 喂养场景: 拌饭最佳伴侣/骗水神器。

### SKU 2: 跃力 (Senior Foria) - 肉粉关节管理款
- 定位: 面向关节日常管理、活动状态维护、长期喂养执行门槛优化的营养品。
- 受众补充: 马来西亚华人养狗家庭、关注适口性和骗水执行的人群、老龄犬/活动量下降犬/需要长期关节支持的犬只。
- 核心卖点:
    1) 纯植物基发酵 NAG: 用于关节日常支持与长期管理表达，不要写成治疗/修复承诺。
    2) 高适口性: 更适合拌粮、兑水、手喂等日常执行场景。
    3) 骗水友好: 可自然融入日常饮水和喂养流程，降低坚持门槛。
    4) 长期管理导向: 强调“吃得下、喝得进、能长期做”，而不是夸张疗效。
- 喂养场景: 拌粮、兑水、手喂、饭后观察、散步前后管理。
- 喂食: 1条兑30-50ml温水，或拌粮/手喂。

### SKU 3: 畅清 (Gut Care) - 天蓝肠道款
- 喂养场景: 拌饭最佳伴侣/骗水神器。

---
## 🗣️ 第四部分：马来西亚华人语言特点与文案风格指南
- 自然中英混用 + 少量马来语口头禅（Aiyo、lah、lor、steady 等），中文为主英文为辅。
- 自然不刻意，保持可读性。

---
## ✅ 合规边界（强制执行）
- 严禁虚构/夸大疗效、热度、数据。
- 禁止输出不在事实库里的“科学数值结论/绝对化结论”（例如“3倍吸收/0 BCM-7”等），除非事实库明确给出且允许对外表达。
'''


def _candidate_model_ids():
    seen = set()
    for raw in MODEL_PRIORITY:
        if not raw:
            continue
        for candidate in (raw, raw.replace("models/", "", 1)):
            candidate = candidate.strip()
            if candidate and candidate not in seen:
                seen.add(candidate)
                yield candidate



def _build_generate_url(model_id: str) -> str:
    if "generativelanguage.googleapis.com" in BASE_URL:
        return f"{BASE_URL}/v1beta/{model_id}:generateContent"
    normalized = model_id.replace("models/", "", 1)
    return f"{BASE_URL}/v1beta/models/{normalized}:generateContent"



def _extract_response_text(data: dict) -> str:
    candidates = data.get("candidates") or []
    if not candidates:
        return ""
    content = candidates[0].get("content")
    if isinstance(content, list):
        try:
            return content[0]["parts"][0]["text"]
        except Exception:
            return ""
    try:
        return content["parts"][0]["text"]
    except Exception:
        return ""



def call_gemini_with_retry(prompt: str):
    if not API_KEY:
        raise RuntimeError("Missing GEMINI_API_KEY / GOOGLE_API_KEY")

    headers = build_auth_headers(API_KEY, BASE_URL)
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.8},
    }

    for model_id in _candidate_model_ids():
        print(f"  - 尝试使用模型: {model_id}")
        for attempt in range(1, 3):
            try:
                response = requests.post(
                    _build_generate_url(model_id),
                    json=payload,
                    timeout=90,
                    headers=headers,
                )
                if response.status_code != 200:
                    print(f"    ❌ 模型报错 ({response.status_code}) [attempt {attempt}/2]: {response.text[:200]}")
                    if response.status_code in {429, 500, 502, 503, 504} and attempt < 2:
                        continue
                    break

                data = response.json()
                text = _extract_response_text(data)
                if "绘图指令" not in text:
                    print("    ❌ 返回缺少绘图指令，重试下一个模型...")
                    break
                return text
            except Exception as e:
                print(f"    ❌ 网络错误 [attempt {attempt}/2]: {e}")
                if attempt >= 2:
                    break
    return None


def _ensure_brand_lines(text: str) -> str:
    if not text:
        return text
    out = text.rstrip()
    for line in BRAND_LINES:
        if line not in out:
            out += "\n" + line
    return out


def _ensure_fixed_tags(text: str) -> str:
    if not text:
        return text
    out = text.rstrip()
    missing = [t for t in FIXED_TAGS if t not in out]
    if missing:
        out += "\n" + " ".join(missing)
    return out


def parse_output(raw_content: str):
    text = (raw_content or "").strip()

    title = re.search(r"标题：\s*(.*?)(?:\n|$)", text, re.DOTALL)
    body = re.search(r"正文：\s*(.*?)(?:\n(?:AI)?绘图指令：|$)", text, re.DOTALL)
    prompts = re.search(r"(?:AI)?绘图指令：\s*(.*)", text, re.DOTALL)

    if not title:
        title = re.search(r"^#*\s*([^\n]{4,40})$", text, re.MULTILINE)
        if not title:
            title = re.search(r"\*\*([^\n]{4,40})\*\*", text)

    if not body:
        body = re.search(
            r"\*\*小红书文案\*\*\s*(.*?)(?:\n\s*---\s*\n\s*\*\*AI绘图指令|\n\s*\*\*AI绘图指令|$)",
            text,
            re.DOTALL,
        )

    if not prompts:
        prompts = re.search(r"\*\*AI绘图指令.*?\*\*\s*(.*)$", text, re.DOTALL)

    parsed_title = title.group(1).strip() if title else "【标题生成失败】"
    parsed_body = re.sub(r"\*\*|\*", "", body.group(1).strip()) if body else "【正文生成失败】"
    parsed_prompts = prompts.group(1).strip() if prompts else "【绘图指令生成失败】"

    parsed_body = re.sub(r"^小红书文案\s*", "", parsed_body).strip()
    parsed_prompts = re.sub(r"^AI绘图指令\s*(\(.*?\))?\s*", "", parsed_prompts).strip()

    parsed_body = _ensure_brand_lines(parsed_body)
    parsed_body = _ensure_fixed_tags(parsed_body)

    return parsed_title, parsed_body, parsed_prompts


def _normalize_title_prefix(title: str) -> str:
    t = (title or "").strip()
    t = re.sub(r"^[🇲🇾\s]+", "", t)
    return f"🇲🇾 {t}" if t else "🇲🇾 Glumoo"


def _trim_title_len(title: str, max_len: int = 20) -> str:
    t = (title or "").strip()
    if len(t) <= max_len:
        return t
    return t[:max_len].rstrip("，。！？、：； ")


def _rewrite_search_sku2_title(title: str, fields: dict, content_type: str, product_focus: str) -> str:
    strategy = fields.get("strategy", "")
    pain_point = fields.get("pain_point", "")
    audience = fields.get("audience", "")
    if strategy != "search":
        return _trim_title_len(_normalize_title_prefix(title))
    if "跃力" not in product_focus:
        return _trim_title_len(_normalize_title_prefix(title))

    has_dog = any(k in f"{pain_point} {audience} {product_focus}" for k in ["狗", "犬", "老龄犬", "挑食狗狗"])
    if not has_dog:
        return _trim_title_len(_normalize_title_prefix(title))

    template_candidates = [
        "🇲🇾 老龄犬关节管理怎么喂",
        "🇲🇾 挑食狗狗关节粉怎么喂",
        "🇲🇾 跃力适口性实测怎么喂",
        "🇲🇾 狗狗行动变慢怎么喂跃力",
    ]

    lower_title = title or ""
    if "挑食" in lower_title:
        picked = template_candidates[1]
    elif "适口" in lower_title or content_type == "体验":
        picked = template_candidates[2]
    elif "行动变慢" in lower_title or "关节" in lower_title:
        picked = template_candidates[3]
    else:
        picked = template_candidates[0]
    return _trim_title_len(picked)


def _rewrite_search_sku2_body(body: str, fields: dict, product_focus: str) -> str:
    strategy = fields.get("strategy", "")
    if strategy != "search" or "跃力" not in product_focus:
        return body

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body.strip()) if p.strip()]
    if not paragraphs:
        return body

    brand_paragraphs = []
    content_paragraphs = []
    for p in paragraphs:
        if any(line in p for line in BRAND_LINES) or any(tag in p for tag in FIXED_TAGS):
            brand_paragraphs.append(p)
        else:
            content_paragraphs.append(p)

    intro = "如果你家是老龄犬、活动量下降，或者本身很挑食，做关节日常管理时最怕的不是买不到，而是它根本不肯吃。\n我这次看的是两个点：适口性够不够、兑水拌粮后能不能长期坚持。"

    if content_paragraphs:
        content_paragraphs[0] = intro
    else:
        content_paragraphs = [intro]

    rebuilt = "\n\n".join(content_paragraphs + brand_paragraphs).strip()
    return rebuilt


def strategy_fields():
    return {
        "strategy": os.environ.get("XHS_STRATEGY", "discovery"),
        "strategy_brief": os.environ.get("XHS_STRATEGY_BRIEF", "").strip(),
        "audience": os.environ.get("XHS_AUDIENCE", "马来西亚养宠家庭").strip(),
        "pain_point": os.environ.get("XHS_PAIN_POINT", "宠物日常营养管理").strip(),
        "scenario": os.environ.get("XHS_SCENARIO", "马来西亚华人家庭日常养宠场景").strip(),
        "conversion_goal": os.environ.get("XHS_CONVERSION_GOAL", "激发兴趣与收藏").strip(),
        "core_keywords": os.environ.get("XHS_CORE_KEYWORDS", "Glumoo, 宠物营养, 马来西亚养宠").strip(),
        "pet_type": os.environ.get("XHS_PET_TYPE", "pet").strip(),
        "pet_breed": os.environ.get("XHS_PET_BREED", "马来西亚家庭常见家养宠物（不锁定单一品种）").strip(),
        "pet_anchor": os.environ.get("XHS_PET_ANCHOR", "家养感强、自然耐看、不是赛级摆拍风、适合真实家庭记录").strip(),
        "cover_copy_rule": os.environ.get("XHS_COVER_COPY_RULE", "封面必须带强关联短文案").strip(),
        "packaging_rule": os.environ.get("XHS_PACKAGING_RULE", "产品外盒与小包装必须和SKU严格一致，不可串包装").strip(),
        "copy_image_match_rule": os.environ.get("XHS_COPY_IMAGE_MATCH_RULE", "文案和生图必须共享同一只宠物、同一品种、同一人物、同一场景层级").strip(),
    }


def build_strategy_prompt(fields: dict, content_type: str) -> str:
    strategy = fields["strategy"]
    audience = fields["audience"]
    pain_point = fields["pain_point"]
    scenario = fields["scenario"]
    conversion_goal = fields["conversion_goal"]
    core_keywords = fields["core_keywords"]
    pet_type = fields["pet_type"]
    pet_breed = fields["pet_breed"]
    pet_anchor = fields["pet_anchor"]
    cover_copy_rule = fields["cover_copy_rule"]
    packaging_rule = fields["packaging_rule"]
    copy_image_match_rule = fields["copy_image_match_rule"]
    extra_brief = fields["strategy_brief"]

    common = f'''
商业上下文（必须消化后再写，不要原样照抄）：
- 当前策略: {strategy}
- 目标人群: {audience}
- 核心痛点: {pain_point}
- 真实场景: {scenario}
- 转化目标: {conversion_goal}
- 核心关键词: {core_keywords}
- 宠物类型: {pet_type}
- 宠物品种: {pet_breed}
- 宠物外貌锚点: {pet_anchor}
- 封面文案规则: {cover_copy_rule}
- 包装规则: {packaging_rule}
- 图文一致规则: {copy_image_match_rule}
{extra_brief}
'''

    if strategy == "search":
        return common + f'''
【搜索页打法】
你现在不是在写泛种草文，而是在拦截用户决策。
要求：
1) 标题优先围绕“核心词 + 细分人群 + 痛点/场景”来写，避免空泛情绪词。
2) 正文结构优先使用：问题/症状 -> 原因解释 -> 解决方案 -> 使用方式/判断依据 -> 产品作为可选解法。
3) 语气要像懂用户的人，不要像广告，不要追求虚高互动。
4) 尽量让用户看完感觉“这篇正好说的是我”。
5) 在不堆砌的前提下，自然融入搜索词和场景词。
6) {content_type} 类型也要服从搜索页逻辑，重点是转化和决策支持。
7) 如果内容类型是“体验”，也必须写出：适合谁、为什么选它、怎么喂更容易执行、观察哪些日常变化；不能只写情绪体验。
8) 未被商业上下文明确指定时，禁止擅自把案例缩成“小贵宾/小泰迪/单一明星犬种”的第一人称自述。
9) 标题优先套用这几类骨架之一：
   - 人群 + 问题 + 方案：如“老龄犬关节管理，我为什么选这种喂法”
   - 场景 + 痛点 + 判断：如“挑食狗狗不肯吃关节粉？我怎么判断要不要换喂法”
   - 结果 + 方法：如“想让它更愿意吃，我后来改成这样喂”
10) 搜索型正文第一段优先直接点题“谁遇到什么问题”，不要一上来先铺太长情绪。
优先可借用这些内容模板：求助型、测评/避雷型、经验科普型、晒结果型、体验教程型。
'''

    return common + f'''
【发现页打法】
你现在是在做货找人的情绪种草。
要求：
1) 标题优先制造第一眼吸引力、生活方式代入感和想点开的冲动。
2) 正文结构优先使用：生活场景/情绪切口 -> 真实体验/前后变化 -> 产品自然出现 -> 评论区互动承接。
3) 允许有一点向往感、轻松感，但不要悬浮，不要硬广。
4) 要让用户在本来没有明确需求时，也会觉得“这个好像适合我家毛孩”。
5) {content_type} 类型也要服从发现页逻辑，重点是画面感、情绪价值和收藏分享欲。
优先可借用这些内容模板：日常陪伴、轻体验、反差前后、周末生活感、低门槛种草。
'''


def generate_smart(date_str, theme, product_focus, holiday=None, content_type="科普"):
    print(f"🚀 开始生产 {date_str} - {theme} | 类型: {content_type}...")
    if holiday:
        print(f"✨ 节日模式已激活: {holiday}")

    holiday_instruction = ""
    if holiday:
        holiday_instruction = f"\n节日背景：今天是马来西亚公共假期 {holiday}。请将该节日对应的本地生活方式、团聚/返乡/open house/节庆问候或城市假期氛围自然融入内容；要有马来西亚在地感，但不要写成硬广祝福文。"

    fields = strategy_fields()
    strategy_prompt = build_strategy_prompt(fields, content_type)

    sop_prompt = f'''你是一位严格遵循品牌资料的 Glumoo 内容运营。{holiday_instruction}
你的唯一事实来源是这份"产品事实库"：
{CORE_KNOWLEDGE_BASE}

内容类型：{content_type}
- 若为“科普”：采用“症状/异常行为 -> 原因解释 -> 可执行建议 -> 产品作为可选解决方案”的结构，语气专业但不说教。
- 若为“体验”：采用“使用前后对比 + 过程记录 + 真实感受”的结构；但如果当前策略是 search，必须额外写出“适合谁 / 为什么选它 / 怎么喂更容易执行 / 看什么日常变化”，不能只写主观感受。
- 若为“故事”：采用“陪伴叙事 + 生活细节 + 情绪价值”的结构。
- 若为“挑战”：给出可参与的挑战玩法与话题标签。
- 若为“转化”：给出更偏晒单/开箱/购买建议的结构，但不夸大。
- 若为“对比”：采用“使用场景对比/人群对比/方案对比”的结构，帮助用户选型。
- 若为“测评”：采用“多维评价 + 真实体验 + 适用人群”的结构。
- 若为“避雷”：采用“常见误区/错误做法 -> 正确判断”的结构，但不要恐吓。
- 若为“教程”：采用“步骤拆解 + 使用门槛降低 + 新手友好”的结构。
- 若为“搜索”：按高意图搜索内容来写，优先解决问题。

最高指令：
1) 严禁虚构任何事实库中不存在的细节。
2) 禁止输出任何不在事实库中的“科学数值结论/绝对化结论”。
3) 围绕“{product_focus}”创作关于“{theme}”的小红书内容。
4) SEO 标签：正文末尾必须包含“5个固定标签 + 5个动态爆款标签”。固定标签必须完整包含：{' '.join(FIXED_TAGS)}
5) 语言风格：马来西亚华人口吻，中英混杂自然（Aiyo、lah、lor、steady 等），但保持中文为主。
6) 若商业上下文没有明确指定单一宠物品种，禁止擅自收窄成“小贵宾/泰迪/单一明星犬种”第一人称体验文；优先写成可覆盖马来西亚华人家庭常见家养犬/猫的真实日常场景。
7) 若当前策略是 search，正文必须优先服务“问题判断 + 方案选择 + 执行门槛降低”，不能写成纯情绪种草小作文；即使是“体验”类型，也要保留判断依据、使用方式或决策线索。
8) SKU2（跃力）若用于狗关节场景，优先输出“家长视角的长期管理记录/判断”，不要写成猫场景，不要把重点落在可爱品种人设上。
9) 对 SKU2 的表达优先强调：适口性、骗水友好、长期执行门槛、日常观察感受；避免生成“精准修复、治疗级、肝肾无负担、吸收率优”等强疗效/强医药感措辞。
10) 若当前为 search 且 SKU2 为狗关节场景，标题不要写成泛情绪句或纯陪伴感标题，优先写“老龄犬 / 挑食狗狗 / 关节管理 / 兑水拌粮 / 适口性实测”这一类可搜索表达。
11) 若当前为 search，正文首段前两句内必须出现“人群 + 问题/场景 + 当前做法/判断方向”三要素，减少空泛铺垫。
12) 文案与绘图必须严格共用同一份角色设定：若写狗，就必须明确为同一只狗；若写到具体品种，绘图中必须是同一具体品种；若出现人物，人物在所有图片中保持同一人，年龄感/发型/穿搭不能乱跳；若设定为别墅/高端社区/condo，则整组图场景层级不得漂移。
13) 输出绘图指令时，图片1必须先定义“宠物品种 + 外貌锚点 + 人物身份 + 场景层级”，图片2-5必须明确写出“沿用图片1相同设定，不得改变品种/人物/场景”。
14) 如果正文中是狗/猫但没有具体品种，也必须在绘图指令里补成一个固定具体品种，禁止整组图使用模糊泛宠物描述。
15) 每张图都要带适量图片文案：封面只放1句强关联标题；内页每张最多1句短文案，可加1-2个小标签，但禁止满屏大字、海报风、强广告排版。

【强制品牌口径】正文中必须同时包含以下三句（建议放在结尾固定三行）：
- {BRAND_LINES[0]}
- {BRAND_LINES[1]}
- {BRAND_LINES[2]}

{strategy_prompt}
'''

    raw_content = call_gemini_with_retry(sop_prompt)

    if raw_content:
        title, body, prompts = parse_output(raw_content)
        title = _rewrite_search_sku2_title(title, fields, content_type, product_focus)
        body = _rewrite_search_sku2_body(body, fields, product_focus)

        folder_name = f"{date_str}_{holiday or theme}_{product_focus.split(':')[0]}_v4.6.2"
        output_dir = os.path.join(BASE_DIR, re.sub(r"[\s/:]+", "_", folder_name))
        os.makedirs(output_dir, exist_ok=True)

        with open(os.path.join(output_dir, "01_正文与标签_复制即发.txt"), "w", encoding="utf-8") as f:
            f.write(f"{title}\n\n{body}")
        print(f"✅ 正文已写入: {os.path.join(output_dir, '01_正文与标签_复制即发.txt')}")

        with open(os.path.join(output_dir, "02_生图提示词_中文精修.txt"), "w", encoding="utf-8") as f:
            f.write(prompts)
        print(f"✅ 绘图指令已写入: {os.path.join(output_dir, '02_生图提示词_中文精修.txt')}")

    else:
        print("💥 生产事故：所有模型均无法响应。")


def lookup_malaysia_public_holiday(date_obj: datetime.datetime):
    iso_date = date_obj.strftime("%Y-%m-%d")
    mmdd = date_obj.strftime("%m-%d")
    return MALAYSIA_PUBLIC_HOLIDAYS_BY_DATE.get(iso_date) or MALAYSIA_PUBLIC_HOLIDAYS_BY_MMDD.get(mmdd)


def get_malaysia_context():
    forced_date = os.environ.get("XHS_DATE", "").strip()
    forced_theme = os.environ.get("XHS_THEME", "").strip()
    forced_product = os.environ.get("XHS_PRODUCT_FOCUS", "").strip()

    now = datetime.datetime.now()
    if forced_date:
        try:
            now = datetime.datetime.strptime(forced_date, "%Y-%m-%d")
        except ValueError:
            pass

    weekday = now.weekday()
    holiday = lookup_malaysia_public_holiday(now)

    if forced_theme and forced_product:
        return now.strftime("%Y-%m-%d"), forced_theme, forced_product, None

    optimized = get_optimized_schedule(now)
    if optimized:
        return optimized

    if holiday:
        theme, sku = f"{holiday} 特别策划", "SKU 1: 多维力 (Multiforce)"
    elif weekday == 0:
        theme, sku = "新一周活力开启：告别周一综合症", "SKU 1: 多维力 (Multiforce) - 深蓝关节款"
    elif weekday == 6:
        theme, sku = "一周健康总结：爱与陪伴的记录", "SKU 2: 跃力 (Senior Foria) - 肉粉关节管理款"
    else:
        theme, sku = "日常健康守护：肠胃好便便香", "SKU 3: 畅清 (Gut Care) - 天蓝肠道款"

    return now.strftime("%Y-%m-%d"), theme, sku, holiday


def get_optimized_schedule(date_obj):
    date_str = date_obj.strftime("%Y-%m-%d")
    weekday = date_obj.weekday()

    optimized_schedule = {
        0: {"theme": "元气周一：多宠家庭的活力早餐", "product": "SKU 1: 多维力 (Multiforce) - 深蓝关节款"},
        1: {"theme": "肠道健康日：告别软便烦恼", "product": "SKU 3: 畅清 (Gut Care) - 天蓝肠道款"},
        2: {"theme": "肠道健康日：告别软便烦恼", "product": "SKU 3: 畅清 (Gut Care) - 天蓝肠道款"},
        3: {"theme": "多宠家庭解决方案：一包搞定所有", "product": "SKU 3: 畅清 (Gut Care) - 天蓝肠道款"},
        4: {"theme": "周末前的关节准备：带它去公园", "product": "SKU 1: 多维力 (Multiforce) - 深蓝关节款"},
        5: {"theme": "周末亲子时光：和毛孩子的甜蜜约会", "product": "SKU 1: 多维力 (Multiforce) - 深蓝关节款"},
        6: {"theme": "一周健康总结：粉丝真实反馈分享", "product": "SKU 2: 跃力 (Senior Foria) - 肉粉关节管理款"},
    }

    holiday = lookup_malaysia_public_holiday(date_obj)
    if holiday:
        return date_str, f"{holiday} 特别策划", "SKU 1: 多维力 (Multiforce)", holiday

    if weekday in optimized_schedule:
        schedule = optimized_schedule[weekday]
        return date_str, schedule["theme"], schedule["product"], None

    return None


if __name__ == "__main__":
    content_type = os.environ.get("CONTENT_TYPE", "科普")

    date_str, theme, sku, holiday = get_malaysia_context()
    print(f"🚀 Glumoo 动态生产线 [STRATEGY UPGRADE] | 日期: {date_str} | 任务: {theme} | 类型: {content_type}")
    generate_smart(date_str, theme, sku, holiday=holiday, content_type=content_type)
