from types import SimpleNamespace
from unittest.mock import patch

import pytest

from disc_report import calculate_usage_precent, get_disk_usage_report


@pytest.mark.parametrize(
    ("used", "total", "expected"),
    [
        (0, 100, 0.0),
        (50, 100, 50.0),
        (1, 3, 33.33),
    ],
)
def test_calculate_usage_precent(used, total, expected):
    assert calculate_usage_precent(used, total) == expected


@pytest.mark.parametrize(
    ("used", "expected_status"),
    [
        (79, "OK"),
        (80, "WARNING"),
        (89, "WARNING"),
        (90, "CRITICAL"),
        (100, "CRITICAL"),
    ],
)
def test_get_disk_usage_report_assigns_status(used, expected_status):
    disk_usage = SimpleNamespace(total=100, used=used, free=100 - used)

    with patch("disc_report.shutil.disk_usage", return_value=disk_usage):
        report = get_disk_usage_report("/example", warning=80, critical=90)

    assert report["status"] == expected_status
    assert report["usage_percent"] == float(used)
    assert report["total"] == 100
    assert report["used"] == used
    assert report["free"] == 100 - used


def test_get_disk_usage_report_uses_defaults():
    disk_usage = SimpleNamespace(total=100, used=85, free=15)

    with patch(
        "disc_report.shutil.disk_usage", return_value=disk_usage
    ) as mocked_disk_usage:
        report = get_disk_usage_report(None, warning=None, critical=None)

    mocked_disk_usage.assert_called_once_with("/")
    assert report["path"] == "/"
    assert report["status"] == "WARNING"


@pytest.mark.parametrize(
    ("warning", "critical"),
    [
        (-1, 90),
        (90, 90),
        (95, 90),
        (80, 101),
    ],
)
def test_get_disk_usage_report_rejects_invalid_thresholds(warning, critical):
    with patch("disc_report.shutil.disk_usage") as mocked_disk_usage:
        with pytest.raises(ValueError, match="0 <= warning < critical <= 100"):
            get_disk_usage_report("/", warning=warning, critical=critical)

    mocked_disk_usage.assert_not_called()
