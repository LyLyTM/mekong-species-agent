"""Deterministic Mekong Delta species lookup tool (no network, no LLM).

Real tool execution for the ASI:One agent: searches a curated local dataset,
filters by habitat, and builds a field-observation checklist.

v2 (from Merry Shipmas tester feedback, @allen, 20 Dec 2026): replies mirror
the user's language. English prompts get an English reply with the Vietnamese
name as a gloss; Vietnamese prompts (with or without diacritics) stay
Vietnamese. English common names are searchable, including "Mekong giant
catfish" (Cá tra dầu, *Pangasianodon gigas*).
"""
from __future__ import annotations

import re
import unicodedata

SPECIES = [
    {"name": "Sếu đầu đỏ", "en": "Sarus crane", "latin": "Antigone antigone",
     "habitat": "wetland",
     "fact": "Loài chim biểu tượng của Tràm Chim, Đồng Tháp; ăn củ năng vào mùa khô.",
     "fact_en": "Iconic bird of Tram Chim, Dong Thap; feeds on water chestnuts in the dry season.",
     "observe": "Quan sát lúc sáng sớm ở bãi cỏ ngập nước, giữ khoảng cách xa.",
     "observe_en": "Watch at dawn on flooded grassland, keeping a long distance."},
    {"name": "Cây tràm", "en": "Melaleuca tree", "latin": "Melaleuca cajuputi",
     "habitat": "wetland",
     "fact": "Rừng tràm giữ nước phèn, là nơi trú của nhiều loài chim nước.",
     "fact_en": "Melaleuca forest holds acidic water and shelters many waterbirds.",
     "observe": "Ghi mật độ cây và mực nước dưới tán.",
     "observe_en": "Record tree density and the water level under the canopy."},
    {"name": "Sen hồng", "en": "Pink lotus", "latin": "Nelumbo nucifera",
     "habitat": "wetland",
     "fact": "Hoa sen nở rộ mùa nước nổi, hạt và ngó sen đều dùng được.",
     "fact_en": "Lotus blooms in the flood season; seeds and stems are both used as food.",
     "observe": "Đếm hoa nở trên 10 m2 mặt nước.",
     "observe_en": "Count open flowers per 10 m2 of water surface."},
    {"name": "Cá linh", "en": "Siamese mud carp", "latin": "Henicorhynchus siamensis",
     "habitat": "river",
     "fact": "Cá linh về theo mùa nước nổi, là đặc sản đầu mùa lũ.",
     "fact_en": "Arrives with the flood season; a prized early-flood delicacy.",
     "observe": "Ghi ngày nước lên và kích thước cá trung bình.",
     "observe_en": "Record the flood-arrival date and average fish size."},
    {"name": "Cá tra", "en": "Striped catfish", "latin": "Pangasianodon hypophthalmus",
     "habitat": "river",
     "fact": "Cá tra nuôi xuất khẩu chủ lực của ĐBSCL.",
     "fact_en": "The Mekong Delta's main export aquaculture fish.",
     "observe": "Phân biệt cá nuôi ao và cá sông tự nhiên.",
     "observe_en": "Distinguish pond-raised fish from wild river fish."},
    {"name": "Cá tra dầu", "en": "Mekong giant catfish", "latin": "Pangasianodon gigas",
     "habitat": "river",
     "fact": "Một trong những cá nước ngọt lớn nhất thế giới, nguy cấp; sống ở sông Mekong, không bắt/giữ.",
     "fact_en": "One of the world's largest freshwater fish, endangered; lives in the Mekong River — never catch or keep it.",
     "observe": "Chỉ quan sát từ xa, báo cơ quan bảo tồn nếu thấy cá mắc lưới.",
     "observe_en": "Observe only from a distance; alert conservation authorities if one is caught in a net."},
    {"name": "Tôm càng xanh", "en": "Giant river prawn", "latin": "Macrobrachium rosenbergii",
     "habitat": "river",
     "fact": "Tôm càng xanh sống ở nước ngọt và lợ, càng dài ở con đực.",
     "fact_en": "Lives in fresh and brackish water; males have very long claws.",
     "observe": "Đo chiều dài càng so với thân.",
     "observe_en": "Measure claw length relative to body length."},
    {"name": "Bọ rùa", "en": "Ladybird beetle", "latin": "Coccinellidae",
     "habitat": "rice",
     "fact": "Bọ rùa ăn rệp, là thiên địch có ích trên ruộng lúa.",
     "fact_en": "Eats aphids — a helpful natural pest controller in rice fields.",
     "observe": "Đếm bọ rùa trên 10 khóm lúa, ghi mật độ rệp.",
     "observe_en": "Count ladybirds on 10 rice clumps and note aphid density."},
    {"name": "Ong mật", "en": "Asian honey bee", "latin": "Apis cerana",
     "habitat": "rice",
     "fact": "Ong mật thụ phấn cho cây trồng quanh ruộng và vườn.",
     "fact_en": "Pollinates crops around rice fields and gardens.",
     "observe": "Quan sát hướng bay về tổ vào buổi sáng.",
     "observe_en": "Watch the morning flight direction back to the nest."},
    {"name": "Chuồn chuồn", "en": "Dragonfly", "latin": "Anisoptera",
     "habitat": "rice",
     "fact": "Chuồn chuồn săn muỗi và côn trùng nhỏ trên mặt ruộng.",
     "observe": "Ghi màu sắc và vị trí đậu (lá lúa, cọc tre).",
     "fact_en": "Hunts mosquitoes and small insects over the rice field.",
     "observe_en": "Note colours and perch position (rice leaf, bamboo stake)."},
    {"name": "Lúa mùa nổi", "en": "Floating rice", "latin": "Oryza sativa",
     "habitat": "rice",
     "fact": "Lúa mùa nổi vươn theo nước lũ, giống lúa truyền thống ĐBSCL.",
     "fact_en": "Traditional Mekong Delta rice that elongates with rising floodwater.",
     "observe": "Đo chiều cao cây so với mực nước.",
     "observe_en": "Measure plant height relative to the water level."},
]

HABITATS = {
    "wetland": "Đất ngập nước / rừng tràm",
    "river": "Sông nước",
    "rice": "Đồng lúa",
}
HABITATS_EN = {
    "wetland": "Wetland / melaleuca forest",
    "river": "River",
    "rice": "Rice field",
}

_ALIASES = {
    "wetland": ["wetland", "tram", "ngap nuoc", "dam", "sen", "lotus", "crane"],
    "river": ["river", "song", "nuoc noi", "ca", "tom", "catfish", "prawn", "fish"],
    "rice": ["rice", "lua", "ruong", "dong", "ladybird", "bee", "dragonfly"],
}

# Tone-less Vietnamese markers win over English detection, so
# "seu dau do song o dau?" stays Vietnamese while
# "where does the sarus crane live?" gets an English reply.
_VI_MARKERS = {"song", "o", "dau", "loai", "nao", "the", "gi", "khong",
               "quan", "sat", "sinh", "canh", "dong", "lua", "nuoc",
               "seu", "ca", "tom", "cay", "hoa", "cho", "toi", "biet"}
_EN_MARKERS = {"where", "what", "which", "how", "does", "live", "lives",
               "habitat", "species", "tell", "about", "the", "in", "and",
               "catfish", "crane", "lotus", "prawn", "dragonfly", "bee",
               "ladybird", "checklist", "observe", "mekong", "giant"}


def _norm(text: str) -> str:
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if unicodedata.category(c) != "Mn").replace("đ", "d")


def detect_language(user_text: str) -> str:
    """Return 'en' for English prompts, else 'vi' (default)."""
    if any(ord(c) > 127 for c in user_text):
        return "vi"  # Vietnamese diacritics present
    words = set(re.findall(r"[a-z]+", _norm(user_text)))
    if words & _VI_MARKERS and not (words & {"where", "what", "which", "how", "does"}):
        return "vi"
    if words & _EN_MARKERS:
        return "en"
    return "vi"


def search_species(query: str) -> list[dict]:
    q = _norm(query)
    q_words = set(q.split())
    # Exact full-name match first (VN name, EN name, or Latin), so
    # "Mekong giant catfish" hits Cá tra dầu, not generic river fish.
    exact = [s for s in SPECIES
             if _norm(s["name"]) in q or _norm(s["en"]) in q
             or _norm(s["latin"]) in q]
    if exact:
        return exact
    hits = [s for s in SPECIES
            if any(w in q_words for w in _norm(s["name"]).split()
                   if len(w) > 2 and w not in {"dau", "xanh", "hong", "mat"})
            or any(w in q_words for w in _norm(s["en"]).split()
                   if len(w) > 3 and w not in {"giant", "river", "asian"})]
    if hits:
        return hits
    for habitat, aliases in _ALIASES.items():
        if any(a in q for a in aliases):
            return [s for s in SPECIES if s["habitat"] == habitat]
    return []


def build_checklist(species: dict, lang: str = "vi") -> list[str]:
    if lang == "en":
        return [
            f"Confirm species: {species['en']} ({species['name']}, {species['latin']})",
            f"Habitat: {HABITATS_EN[species['habitat']]}",
            f"Observe: {species['observe_en']}",
            "Photo with a size reference; record coordinates and time",
            "Never catch/keep individuals; blur coordinates for sensitive species",
        ]
    return [
        f"Xác nhận loài: {species['name']} ({species['latin']})",
        f"Sinh cảnh: {HABITATS[species['habitat']]}",
        f"Quan sát: {species['observe']}",
        "Chụp ảnh có vật tham chiếu kích thước, ghi tọa độ và thời gian",
        "Không bắt/giữ cá thể; loài nhạy cảm thì làm mờ tọa độ khi chia sẻ",
    ]


def run_tool(user_text: str) -> str:
    """Execute the specialist task and return a structured reply.

    The reply mirrors the user's language (v2 feedback fix).
    """
    lang = detect_language(user_text)
    hits = search_species(user_text)
    if not hits:
        if lang == "en":
            names = ", ".join(f"{s['en']} ({s['name']})" for s in SPECIES)
            return ("### No matching species found\n\n"
                    f"I can look up: {names}. "
                    "Try: 'Where does the sarus crane live?' or "
                    "'Which species live in rice fields?'")
        names = ", ".join(s["name"] for s in SPECIES)
        return ("### Chưa tìm thấy loài phù hợp\n\n"
                f"Tôi tra được các loài: {names}. "
                "Thử hỏi: 'Sếu đầu đỏ sống ở đâu?' hoặc 'loài nào ở đồng lúa?'")
    if lang == "en":
        lines = ["### Mekong Delta species lookup", ""]
        for s in hits[:3]:
            lines += [f"**{s['en']}** ({s['name']}, *{s['latin']}*) — "
                      f"{HABITATS_EN[s['habitat']]}", s["fact_en"], ""]
        lines.append("**Field-observation checklist:**")
        lines += [f"{i}. {item}" for i, item in enumerate(build_checklist(hits[0], "en"), 1)]
        return "\n".join(lines)
    lines = ["### Kết quả tra cứu loài ĐBSCL", ""]
    for s in hits[:3]:
        lines += [f"**{s['name']}** (*{s['latin']}*) — {HABITATS[s['habitat']]}",
                  s["fact"], ""]
    lines.append("**Checklist quan sát thực địa:**")
    lines += [f"{i}. {item}" for i, item in enumerate(build_checklist(hits[0]), 1)]
    return "\n".join(lines)
