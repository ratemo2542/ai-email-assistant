from mail_assistant.cli import main


def test_cli_summarize(monkeypatch, capsys):
    monkeypatch.setattr("sys.argv", ["email-assistant", "summarize", "Hello there."])
    assert main() == 0
    assert "Hello there." in capsys.readouterr().out


def test_cli_writes_output_file(monkeypatch, tmp_path):
    output = tmp_path / "draft.txt"
    monkeypatch.setattr(
        "sys.argv",
        ["email-assistant", "draft", "Can we meet?", "--output", str(output)],
    )
    assert main() == 0
    assert "Thank you" in output.read_text(encoding="utf-8")


def test_cli_rejects_conflicting_input_sources(monkeypatch, capsys, tmp_path):
    source = tmp_path / "email.txt"
    source.write_text("Hello", encoding="utf-8")
    monkeypatch.setattr(
        "sys.argv",
        ["email-assistant", "summarize", "inline", "--file", str(source)],
    )
    assert main() == 2
    assert "not both" in capsys.readouterr().err
