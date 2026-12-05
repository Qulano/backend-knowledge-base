import pytest
import logging_practice

@pytest.fixture
def valid_order():
    return (1, 5000)

def test_process_order_success(valid_order):
    result = logging_practice.process_order(*valid_order)
    assert result["status"] == "Complete" and result["amount"] == valid_order[1]
    
@pytest.mark.parametrize("bad_amount", [0, -1, -500.5])
def test_process_invalid_amount(bad_amount):
    with pytest.raises(ValueError):
        logging_practice.process_order(1, bad_amount)
        
def test_large_order_logs_warning(caplog):
    logging_practice.process_order(1, 200_000)
    assert "Требуется дополнительная проверка" in caplog.text
    
def test_convert_order_with_mock(monkeypatch):
    monkeypatch.setattr(logging_practice, "get_usd_rate", lambda: 95.0)
    result = logging_practice.convert_order_to_rub(10)
    assert result == 950.0
    