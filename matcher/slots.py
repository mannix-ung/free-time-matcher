def time_to_minutes(time):
    hours, mins = time.split(":")
    hours = int(hours) * 60
    mins = int(mins)
    return hours + mins

def minutes_to_time(time):
    hours = time // 60 
    mins = time % 60
    return (f"{hours:02d}:{mins:02d}")
