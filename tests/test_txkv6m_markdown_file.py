import os


def test_txkv6m_markdown_file_exists():
    """Test that the test-txkv6m.md file exists."""
    file_path = os.path.join(os.path.dirname(__file__), "..", "test-txkv6m.md")
    assert os.path.exists(file_path), f"File {file_path} should exist"


def test_txkv6m_markdown_file_has_title():
    """Test that the markdown file contains a title."""
    file_path = os.path.join(os.path.dirname(__file__), "..", "test-txkv6m.md")
    with open(file_path) as f:
        content = f.read()
    assert "# The Art of Mindfulness" in content, "File should contain the title"


def test_txkv6m_markdown_file_has_content():
    """Test that the markdown file contains the expected content."""
    file_path = os.path.join(os.path.dirname(__file__), "..", "test-txkv6m.md")
    with open(file_path) as f:
        content = f.read()
    assert len(content) > 0, "File should contain content"
    assert "Mindfulness" in content, "File should contain the word Mindfulness"
