from app.schemas.archive_item import ArchiveItem


def test_scalar_subject_is_coerced_to_list():
    item = ArchiveItem(id="ia:x", source="internet_archive", title="t", subjects="history", source_url="https://archive.org/details/x")
    assert item.subjects == ["history"]


def test_missing_subject_is_empty_list():
    item = ArchiveItem(id="ia:x", source="internet_archive", title="t", subjects=None, source_url="https://archive.org/details/x")
    assert item.subjects == []
