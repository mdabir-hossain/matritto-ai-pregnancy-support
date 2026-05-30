from datetime import date

import pytest

from app.services.pregnancy_stage_service import PregnancyStageService


def test_pregnancy_week_calculation() -> None:
    service = PregnancyStageService()
    assert service.calculate_pregnancy_week(date(2026, 10, 18), today=date(2026, 5, 24)) == 20


def test_trimester_calculation() -> None:
    service = PregnancyStageService()
    assert service.calculate_trimester(12) == 1
    assert service.calculate_trimester(20) == 2
    assert service.calculate_trimester(32) == 3


def test_invalid_due_date_handling() -> None:
    service = PregnancyStageService()
    with pytest.raises(ValueError):
        service.calculate_pregnancy_week(date(2028, 1, 1), today=date(2026, 5, 24))
