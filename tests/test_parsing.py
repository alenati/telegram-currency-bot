from config import Config
from parsing_tool import manual
import pytest
import runpy

def test_timezone():
    assert Config.TIMEZONE in {"America/Los_Angeles", "Europe/Moscow", "", None, "Moscow"}


@pytest.mark.parametrize("timezone", ["America/Los_Angeles", "Europe/Moscow", "", None, "Moscow"])
def test_manual(timezone, monkeypatch):
    # runpy.run_path(
    #     "parsing_tool/manual.py", init_globals={"timezone_string": timezone},
    # )
    monkeypatch.setattr(Config, "TIMEZONE", timezone)
    runpy.run_path("parsing_tool/manual.py")
