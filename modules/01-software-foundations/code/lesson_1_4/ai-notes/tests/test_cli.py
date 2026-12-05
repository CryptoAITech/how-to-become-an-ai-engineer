from ai_notes.cli import word_count


def test_word_count():
    assert word_count("ship small things") == 3
