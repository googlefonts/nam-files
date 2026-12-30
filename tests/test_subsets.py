from gfsubsets import CodepointsInSubset, SubsetsForCodepoint, SubsetsInFont


def test_expanding_subset_preserves_unique_glyphs():
    unique = CodepointsInSubset("duployan", unique_glyphs=True)
    original = unique.copy()
    expanded = CodepointsInSubset("duployan")

    assert expanded == original | CodepointsInSubset("latin")
    assert unique == original
    assert CodepointsInSubset("duployan", unique_glyphs=True) == original


def test_expanding_extension_preserves_codepoint_lookup():
    omega = ord("Ω")
    original = SubsetsForCodepoint(omega)
    assert omega in CodepointsInSubset("greek-ext")
    assert SubsetsForCodepoint(omega) == original


def test_font_coverage_preserves_khmer_subset(monkeypatch):
    monkeypatch.setattr("gfsubsets.CodepointsInFont", lambda _: {ord("A")})
    original = CodepointsInSubset("khmer", unique_glyphs=True).copy()
    supported = {name for name, *_ in SubsetsInFont("font.ttf", 0)}

    assert "khmer" not in supported
    assert CodepointsInSubset("khmer", unique_glyphs=True) == original


def test_modifying_result_preserves_cached_subset():
    glyphs = CodepointsInSubset("khmer", unique_glyphs=True)
    original = glyphs.copy()
    glyphs.clear()
    assert CodepointsInSubset("khmer", unique_glyphs=True) == original
