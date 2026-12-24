from netlab_ai.parser import analyze_text

def test_extracts_numbered_questions():
    practice = analyze_text("1. ¿Qué es una VLAN?\n2. Configure dos VLAN en el switch.")
    assert len(practice.activities) == 2
    assert practice.activities[0].kind == "pregunta"

def test_page_number_is_preserved():
    practice = analyze_text("[PÁGINA 2]\n1. Explique qué es DHCP.")
    assert practice.activities[0].page == 2

def test_empty_text_is_valid():
    practice = analyze_text("")
    assert practice.activities == []

def test_page_break_keeps_continuation_without_marker():
    practice = analyze_text("[PÁGINA 1]\n1. Configure\n[PÁGINA 2]\ndos VLAN.\n2. Verifique la conexión.")
    assert [(a.page, a.text) for a in practice.activities] == [
        (1, "Configure dos VLAN."), (2, "Verifique la conexión.")
    ]
