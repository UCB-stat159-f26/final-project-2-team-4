from datetime import date

import pandas as pd

from daylight import classify_light, get_sun_times


def test_get_sun_times():
    times = get_sun_times([date(2026, 11, 1)]).iloc[0]
    assert times["Dawn"] < times["Sunrise"] < times["Sunset"] < times["Dusk"]


def test_classify_light():
    events = pd.DataFrame({"Time": pd.to_datetime([
        "2026-11-15 12:00",  # noon
        "2026-11-15 23:00",  # night
        "2026-11-15 17:05",  # between sunset and dusk
    ]).tz_localize("America/Los_Angeles")})
    result = classify_light(events, "Time")
    assert result["Light"].tolist() == ["Daylight", "Dark", "Twilight"]