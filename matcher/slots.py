DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]

def time_to_minutes(time):
    hours, mins = time.split(":")
    hours = int(hours) * 60
    mins = int(mins)
    return hours + mins

def minutes_to_time(time):
    hours = time // 60 
    mins = time % 60
    return (f"{hours:02d}:{mins:02d}")

def merge_blocks(blocks):

    blocks.sort()
    if not blocks:
        return []
    result = [blocks[0]]
    

    for block in blocks[1:]:
        if result[-1][1] >= block[0]:
            result[-1][1] = max(result[-1][1], block[1])
        else:
            result.append(block)

    return result

def free_gaps(merged, day_start=480, day_end=1260):
    free = day_start
    gaps = []

    for block in merged:
        if free < min(block[0], day_end):
            gaps.append([free, min(block[0], day_end)])
        free = max(free, block[1])
    if free < day_end:
        gaps.append([free, day_end])
    
    return gaps

def find_free_slots(people):
    results = {}
    for day in DAYS:
        blocks = []
        for person in people:
            for busy in person["busy"]:
                if busy["day"] == day:
                    busy_start = time_to_minutes(busy['start'])
                    busy_end = time_to_minutes(busy['end'])
                    blocks.append([busy_start, busy_end])
        gaps = free_gaps(merge_blocks(blocks))
        result = [[minutes_to_time(start), minutes_to_time(end)] for start, end in gaps]
        results[day] = result
    return results

def is_free(t, day_slots):
    for start, end in day_slots:
        if time_to_minutes(start) <= t and time_to_minutes(end) >= t +30:
            return True
    return False
