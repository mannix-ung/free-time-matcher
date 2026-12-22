import streamlit as st
from matcher.slots import find_free_slots, time_to_minutes, minutes_to_time, DAYS, is_free
import json
import pandas as pd

st.title("Free Time Matcher")
with open("data/sample_timetables.json") as f:
    people = json.load(f)

free = find_free_slots(people)

steps = range(time_to_minutes("08:00"), time_to_minutes("21:00"), 30)
times = [minutes_to_time(i) for i in steps]

grid = {}
for day in DAYS:
    column = []
    for t in steps:
        if is_free(t, free[day]):
            column.append("✅")
        else:
            column.append("")
    grid[day] = column

show = pd.DataFrame(grid, index=times)
st.dataframe(show, height=950)