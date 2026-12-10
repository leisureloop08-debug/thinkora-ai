from app.script_engine.analyzer import analyze_script
from app.storyboard.generator import generate_storyboard

def test_analyzer_counts_words_and_sentences():
    result = analyze_script("A robot wakes up. It opens a door!")
    assert result["word_count"] == 8
    assert result["sentence_count"] == 2

def test_storyboard_creates_one_scene_per_sentence():
    script = "A robot wakes up. It opens a door."
    scenes = generate_storyboard(script, analyze_script(script))
    assert len(scenes) == 2
    assert scenes[0]["scene_number"] == 1
    assert scenes[1]["narration"] == "It opens a door."
