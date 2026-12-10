from app.project_manager import ProjectManager

def test_project_round_trip(tmp_path):
    manager = ProjectManager()
    project = {"name":"Demo","format":"9:16","script":"A small story.","analysis":{"word_count":3},"scenes":[{"scene_number":1,"title":"Opening"}]}
    path = manager.save(project, tmp_path / "demo.thinkora.json")
    loaded = manager.load(path)
    assert loaded["name"] == "Demo"
    assert loaded["scenes"][0]["title"] == "Opening"
