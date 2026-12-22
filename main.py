import os

ENTRY = (
    "As his fridge, I can confirm: he commits to 3 open mustards, a "
    "yoghurt from October he calls 'still brave,' and a pickle jar "
    "that outlived two girlfriends — but at 2 a.m. he always comes "
    "back to me."
)


# Construction notes (fridge-dating-profile):
# - Candidates drafted (5+): mustard-commitment, lonely-pickle,
#   mystery-tub, brave-yoghurt and foil-parcel profiles. Pairwise against
#   the brief (humour first, then specificity/surprise, then a consistent
#   fridge voice) the winner keeps one voice throughout: the fridge as
#   the only witness willing to write the profile honestly.
# - Beat 1 is the fridge claiming authorship: 'As his fridge, I can
#   confirm' — the appliance holds the voice from the first word.
# - Beat 2 is the inventory evidence: 3 open mustards, an October yoghurt
#   he calls 'still brave' (a second, quoted voice), and — added in the
#   2026-12-22 deepening — a pickle jar that outlived two girlfriends,
#   the relationship beat that sets up the ending.
# - Hinge (research audit): 'commits' opens as a joke about condiments
#   and changes meaning after 'girlfriends' — the only commitment he
#   keeps is to the fridge. Beat 3 is the punch itself, not a stated
#   conclusion: at 2 a.m. he always comes back to me.
# - The requirements API for this bounty states no explicit character
#   cap for the line, so the entry is kept inside the caps used by
#   sibling one-line bounties (self-check cap 200).
MAX_CHARS = 200


def _self_check(text):
    """Verify the entry fits the brief without changing its output."""
    assert isinstance(text, str) and text.strip(), "entry must be non-empty"
    assert text == text.strip(), "entry must not carry stray outer whitespace"
    assert "\n" not in text and "\r" not in text, "entry must stay on one line"
    assert "  " not in text, "entry must not contain double spaces"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    return len(text)


def main():
    _self_check(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
