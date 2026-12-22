from matcher.slots import time_to_minutes, minutes_to_time, merge_blocks, free_gaps, find_free_slots, is_free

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

def test_free_gaps():
    assert free_gaps([]) == [[480, 1260]]
    assert free_gaps([[600, 700]]) == [[480, 600], [700, 1260]]
    assert free_gaps([[480, 600]]) == [[600, 1260]]
    assert free_gaps([[420, 540]]) == [[540, 1260]]
    assert free_gaps([[400, 1300]]) == []
    assert free_gaps([[1300, 1400]]) == [[480, 1260]]
    assert free_gaps([[360, 420]]) == [[480, 1260]]
    assert free_gaps([[600, 1260], [1300, 1400]]) == [[480,600]]

def test_find_free_slots():
    people = [
        {"name": "A", "busy": [{"day": "Mon", "start": "09:00", "end": "11:00"}]},
        {"name": "B", "busy": [
            {"day": "Mon", "start": "10:00", "end": "12:00"},
            {"day": "Tue", "start": "08:00", "end": "21:00"},
        ]},
    ]
    result = find_free_slots(people)
    assert result["Mon"] == [["08:00", "09:00"], ["12:00", "21:00"]]
    assert result["Tue"] == []
    assert result["Wed"] == [["08:00", "21:00"]]

def test_is_free():
    assert is_free(870, [["14:30", "21:00"]]) == True
    assert is_free(840, [["14:30", "21:00"]]) == False