"""Helper functions to classify events by daylight in Berkeley, CA."""

from zoneinfo import ZoneInfo

import pandas as pd
from astral import LocationInfo
from astral.sun import sun

TIMEZONE = "America/Los_Angeles"

# Approximate coordinates of Berkeley, CA
BERKELEY = LocationInfo("Berkeley", "USA", TIMEZONE, 37.8716, -122.2727)


def get_sun_times(dates):
    """Compute dawn, sunrise, sunset and dusk in Berkeley for each date.

    Parameters
    ----------
    dates : iterable of datetime.date
        Dates to compute sun times for.

    Returns
    -------
    pandas.DataFrame
        One row per date with columns Date, Dawn, Sunrise, Sunset and Dusk
        (timezone-aware, America/Los_Angeles). Dawn and dusk correspond to
        civil twilight.
    """
    tz = ZoneInfo(TIMEZONE)
    rows = []
    for d in sorted(set(dates)):
        s = sun(BERKELEY.observer, date=d, tzinfo=tz)
        rows.append({"Date": d, "Dawn": s["dawn"], "Sunrise": s["sunrise"],
                     "Sunset": s["sunset"], "Dusk": s["dusk"]})
    return pd.DataFrame(rows)


def classify_light(df, time_col):
    """Add sun times and a light classification to each event.

    Parameters
    ----------
    df : pandas.DataFrame
        Data with a timezone-aware datetime column.
    time_col : str
        Name of the datetime column.

    Returns
    -------
    pandas.DataFrame
        Copy of `df` with columns Dawn, Sunrise, Sunset, Dusk and Light,
        where Light is "Daylight" (between sunrise and sunset), "Dark"
        (before dawn or after dusk) or "Twilight" (otherwise).
    """
    out = df.copy()
    out["Date"] = out[time_col].dt.date
    out = out.merge(get_sun_times(out["Date"]), on="Date", how="left")

    t = out[time_col]
    out["Light"] = "Twilight"
    out.loc[(t >= out["Sunrise"]) & (t < out["Sunset"]), "Light"] = "Daylight"
    out.loc[(t < out["Dawn"]) | (t >= out["Dusk"]), "Light"] = "Dark"
    return out