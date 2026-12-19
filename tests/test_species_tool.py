import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from species_tool import SPECIES, search_species, build_checklist, run_tool

def test_dataset_complete():
    assert len(SPECIES) == 10
    assert all(s["name"] and s["latin"] and s["habitat"] in {"wetland","river","rice"} for s in SPECIES)

def test_search_by_name_no_diacritics():
    hits = search_species("seu dau do song o dau")
    assert hits and hits[0]["name"] == "Sếu đầu đỏ"

def test_search_by_habitat():
    hits = search_species("loai nao o dong lua")
    assert hits and all(s["habitat"] == "rice" for s in hits)

def test_unknown_species_fallback():
    out = run_tool("khung long o dau")
    assert "Chưa tìm thấy" in out

def test_checklist_and_reply():
    out = run_tool("Cá linh sống ở đâu?")
    assert "Henicorhynchus siamensis" in out and "Checklist" in out
    assert len(build_checklist(SPECIES[0])) == 5

if __name__ == "__main__":
    for name, fn in sorted(globals().items()):
        if name.startswith("test_"):
            fn(); print("PASS", name)
    print("ALL PASS")
