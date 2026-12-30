"""Check that the published family page shows real evidence without opening CAD."""

import json

from qualification.pages import render


def test_family_overview(tmp_path):
    """Show each case purpose, both backend results and actual available pictures.

    ---
    given: a published family with one passing picture and one failed edit.
    expect: both images, correct statuses, case links and no invented image.
    """
    source = tmp_path / "report"
    family = source / "clipped_faces"
    case = family / "case-a"
    solidcraft = case / "solidcraft"
    mitcad = case / "mitcad"
    solidcraft.mkdir(parents=True)
    mitcad.mkdir()
    (source / "snapshot.json").write_text("{}")
    (source / "index.html").write_text("<h1>Cases</h1>")
    (source / "README.md").write_text("# Results\n\n[HTML results](index.html)\n")
    (family / "README.md").write_text(
        "# clipped_faces\n\n| Case | SolidCraft | MitCAD |\n"
        "| --- | --- | --- |\n"
        "| [case-a](case-a/README.md) | FAIL | PASS |\n"
        "| [case-b](case-b/README.md) | DOCUMENTED / OPEN | PASS |\n"
    )
    (case / "README.md").write_text("# case-a\n\nThe same floor must select the same edge.\n\nSource: test")
    (mitcad / "picture.png").write_bytes(b"mitcad picture")
    (solidcraft / "picture.png").write_bytes(b"initial")
    (solidcraft / "edit-01.png").write_bytes(b"failed state")
    (solidcraft / "result.json").write_text(json.dumps({"edits": [{
        "errors": ["Wrong material"], "expected": {"name": "r", "value": "5 mm"},
    }]}))
    other = family / "case-b"
    other.mkdir()
    (other / "README.md").write_text("# case-b\n\nA missing floor reference.\n\nSource: test")
    destination = tmp_path / "site"
    render(source, destination)
    page = (destination / "clipped_faces" / "README.html").read_text()
    assert "2 cases" in page and "MitCAD: 2 passed" in page
    assert "The same floor must select the same edge." in page
    assert 'src="case-a/solidcraft/edit-01.png"' in page
    assert 'src="case-a/mitcad/picture.png"' in page
    assert "After r = 5 mm" in page
    assert 'href="case-a/README.html"' in page
    assert "DOCUMENTED / OPEN" in page and "No picture recorded" in page
    assert 'src="case-b/' not in page
    assert (destination / "clipped_faces/case-a/solidcraft/edit-01.png").read_bytes() == b"failed state"
    assert "family-overview" not in (destination / "clipped_faces/case-a/README.html").read_text().split("<main>")[1]



def test_family_design_groups(tmp_path):
    """A representative is visible; repeated variants are collapsed, not lost."""
    from qualification.pages import family_overview

    family = tmp_path / "clipped_faces"
    for name in ("one", "two"):
        folder = family / name
        folder.mkdir(parents=True)
        (folder / "README.md").write_text("# Case\n\nCheck the same pocket.")
    content = "# Clipped faces\n\n| [one](one/README.md) | PASS | PASS |\n| [two](two/README.md) | FAIL | PASS |\n"
    metadata = {"summary": "Pocket tests", "models": [{
        "title": "Overlapping pockets", "summary": "Change the source face",
        "cases": ["one","two"], "representative": "one",
    }]}
    page = family_overview(family / "README.md", content, metadata)
    visible, collapsed = page.split("<details>", 1)
    assert "Overlapping pockets" in visible
    assert "SolidCraft 1/2 passed" in visible
    assert "two (FAIL / PASS)" in visible
    assert "Show 1 other scenarios" in collapsed
    assert 'href="two/README.html"' in collapsed
