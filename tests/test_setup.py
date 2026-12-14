def test_package_imports():
    """The checks have to import the code they check, so first the import works."""
    import atomic_bpe  # noqa: F401
