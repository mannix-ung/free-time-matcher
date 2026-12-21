from matcher.slots import time_to_minutes, minutes_to_time

def test_time_to_minutes():
    assert time_to_minutes("10:30") == 630
    assert time_to_minutes("00:00") == 0
    assert time_to_minutes("23:59") == 1439

def test_minutes_to_time():
    assert minutes_to_time(630) == "10:30"
    assert minutes_to_time(0) == "00:00"
    assert minutes_to_time(545) == "09:05"
    assert minutes_to_time(1439) == "23:59"
        
