from matcher.slots import time_to_minutes, minutes_to_time, merge_blocks

def test_time_to_minutes():
    assert time_to_minutes("10:30") == 630
    assert time_to_minutes("00:00") == 0
    assert time_to_minutes("23:59") == 1439

def test_minutes_to_time():
    assert minutes_to_time(630) == "10:30"
    assert minutes_to_time(0) == "00:00"
    assert minutes_to_time(545) == "09:05"
    assert minutes_to_time(1439) == "23:59"

def test_merge_blocks():
    assert merge_blocks([]) == []
    assert merge_blocks([[600, 660]]) == [[600, 660]]
    assert merge_blocks([[600, 700], [650, 720]]) == [[600, 720]]
    assert merge_blocks([[800, 900], [600, 700]]) == [[600, 700], [800, 900]]
    assert merge_blocks([[600, 660], [660, 720]]) == [[600, 720]]
    assert merge_blocks([[600, 800], [650, 700]]) == [[600, 800]]
        
