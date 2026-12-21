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