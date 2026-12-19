"""Deterministic Mekong Delta species lookup tool (no network, no LLM).

Real tool execution for the ASI:One agent: searches a curated local dataset,
filters by habitat, and builds a field-observation checklist.
"""
from __future__ import annotations

import unicodedata

SPECIES = [
    {"name": "Sếu đầu đỏ", "latin": "Antigone antigone", "habitat": "wetland",
     "fact": "Loài chim biểu tượng của Tràm Chim, Đồng Tháp; ăn củ năng vào mùa khô.",
     "observe": "Quan sát lúc sáng sớm ở bãi cỏ ngập nước, giữ khoảng cách xa."},
    {"name": "Cây tràm", "latin": "Melaleuca cajuputi", "habitat": "wetland",
     "fact": "Rừng tràm giữ nước phèn, là nơi trú của nhiều loài chim nước.",
     "observe": "Ghi mật độ cây và mực nước dưới tán."},
    {"name": "Sen hồng", "latin": "Nelumbo nucifera", "habitat": "wetland",
     "fact": "Hoa sen nở rộ mùa nước nổi, hạt và ngó sen đều dùng được.",
     "observe": "Đếm hoa nở trên 10 m2 mặt nước."},
    {"name": "Cá linh", "latin": "Henicorhynchus siamensis", "habitat": "river",
     "fact": "Cá linh về theo mùa nước nổi, là đặc sản đầu mùa lũ.",
     "observe": "Ghi ngày nước lên và kích thước cá trung bình."},
    {"name": "Cá tra", "latin": "Pangasianodon hypophthalmus", "habitat": "river",
     "fact": "Cá tra nuôi xuất khẩu chủ lực của ĐBSCL.",
     "observe": "Phân biệt cá nuôi ao và cá sông tự nhiên."},
    {"name": "Tôm càng xanh", "latin": "Macrobrachium rosenbergii", "habitat": "river",
     "fact": "Tôm càng xanh sống ở nước ngọt và lợ, càng dài ở con đực.",
     "observe": "Đo chiều dài càng so với thân."},
    {"name": "Bọ rùa", "latin": "Coccinellidae", "habitat": "rice",
     "fact": "Bọ rùa ăn rệp, là thiên địch có ích trên ruộng lúa.",
     "observe": "Đếm bọ rùa trên 10 khóm lúa, ghi mật độ rệp."},
    {"name": "Ong mật", "latin": "Apis cerana", "habitat": "rice",
     "fact": "Ong mật thụ phấn cho cây trồng quanh ruộng và vườn.",
     "observe": "Quan sát hướng bay về tổ vào buổi sáng."},
    {"name": "Chuồn chuồn", "latin": "Anisoptera", "habitat": "rice",
     "fact": "Chuồn chuồn săn muỗi và côn trùng nhỏ trên mặt ruộng.",
     "observe": "Ghi màu sắc và vị trí đậu (lá lúa, cọc tre)."},
    {"name": "Lúa mùa nổi", "latin": "Oryza sativa", "habitat": "rice",
     "fact": "Lúa mùa nổi vươn theo nước lũ, giống lúa truyền thống ĐBSCL.",
     "observe": "Đo chiều cao cây so với mực nước."},
]

HABITATS = {
    "wetland": "Đất ngập nước / rừng tràm",
    "river": "Sông nước",
    "rice": "Đồng lúa",
}

_ALIASES = {
    "wetland": ["wetland", "tram", "ngap nuoc", "dam", "sen"],
    "river": ["river", "song", "nuoc noi", "ca", "tom"],
    "rice": ["rice", "lua", "ruong", "dong"],
}


def _norm(text: str) -> str:
    text = unicodedata.normalize("NFD", text.lower())
    return "".join(c for c in text if unicodedata.category(c) != "Mn").replace("đ", "d")


def search_species(query: str) -> list[dict]:
    q = _norm(query)
    q_words = set(q.split())
    hits = [s for s in SPECIES if _norm(s["name"]) in q or _norm(s["latin"]) in q
            or any(w in q_words for w in _norm(s["name"]).split()
                   if len(w) > 2 and w not in {"dau", "xanh", "hong", "mat"})]
    if hits:
        return hits
    for habitat, aliases in _ALIASES.items():
        if any(a in q for a in aliases):
            return [s for s in SPECIES if s["habitat"] == habitat]
    return []


def build_checklist(species: dict) -> list[str]:
    return [
        f"Xác nhận loài: {species['name']} ({species['latin']})",
        f"Sinh cảnh: {HABITATS[species['habitat']]}",
        f"Quan sát: {species['observe']}",
        "Chụp ảnh có vật tham chiếu kích thước, ghi tọa độ và thời gian",
        "Không bắt/giữ cá thể; loài nhạy cảm thì làm mờ tọa độ khi chia sẻ",
    ]


def run_tool(user_text: str) -> str:
    """Execute the specialist task and return a structured reply."""
    hits = search_species(user_text)
    if not hits:
        names = ", ".join(s["name"] for s in SPECIES)
        return ("### Chưa tìm thấy loài phù hợp\n\n"
                f"Tôi tra được các loài: {names}. "
                "Thử hỏi: 'Sếu đầu đỏ sống ở đâu?' hoặc 'loài nào ở đồng lúa?'")
    lines = ["### Kết quả tra cứu loài ĐBSCL", ""]
    for s in hits[:3]:
        lines += [f"**{s['name']}** (*{s['latin']}*) — {HABITATS[s['habitat']]}",
                  s["fact"], ""]
    lines.append("**Checklist quan sát thực địa:**")
    lines += [f"{i}. {item}" for i, item in enumerate(build_checklist(hits[0]), 1)]
    return "\n".join(lines)
