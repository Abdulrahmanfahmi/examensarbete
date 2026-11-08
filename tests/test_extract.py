import pytest
import requests

from src import extract


class FalsktSvar:
    """Låtsas vara svaret från SCB, så att testet inte behöver internet."""
    content = "region;värde\n0180 Stockholm;1\n".encode("cp1252")

    def raise_for_status(self):
        pass


def test_fragan_till_scb_ar_ratt():
    assert extract.PARAMS["valueCodes[Alder]"] == "tot"
    assert extract.PARAMS["valueCodes[ContentsCode]"] == "BE0101A2,BE0101A3,BE0101A4"
    assert extract.PARAMS["valueCodes[Tid]"] == "from(2015)"
    assert extract.PARAMS["codelist[Region]"] == "vs_RegionKommun07EjAggr"


def test_extract_sparar_fil_med_tidsstampel(tmp_path, monkeypatch):
    monkeypatch.setattr(extract, "RAW_DIR", tmp_path)
    monkeypatch.setattr(extract.requests, "get", lambda *a, **k: FalsktSvar())

    extract.main()

    filer = list(tmp_path.glob("scb_TAB1212_flyttningar_*.csv"))
    assert len(filer) == 1
    assert filer[0].read_bytes() == FalsktSvar.content


@pytest.mark.api
def test_riktiga_scb_api_svarar():
    """Kräver internet. Körs bara med: uv run pytest -m api"""
    r = requests.get(extract.BASE, params=extract.PARAMS, timeout=60)
    assert r.status_code == 200
    text = r.content.decode("cp1252")
    assert "Stockholm" in text
    assert len(text.splitlines()) >= 291  # rubrikrad + 290 kommuner