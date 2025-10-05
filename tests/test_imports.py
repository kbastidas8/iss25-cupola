def test_frontend_files_exist():
    import os
    from pathlib import Path
    base = Path(__file__).resolve().parents[1] / 'frontend' / 'src'
    assert (base / 'main.py').exists()
    assert (base / 'nasa_api.py').exists()
def test_backend_file_exists():
    import os
    from pathlib import Path
    base = Path(__file__).resolve().parents[1] / 'backend'
    assert (base / 'app.py').exists()
