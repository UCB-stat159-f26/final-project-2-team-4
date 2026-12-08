"""Helper functions to parse the charges listed in the BPD arrests data."""

import re

import pandas as pd

# Matches a charge level at the end of a charge, e.g. "422 (A) - F" or "Warr - Out (F)"
LEVEL_PATTERN = re.compile(r"(?:-\s*([FMI])|\(([FMI])\))\s*$")

LEVEL_NAMES = {"F": "Felony", "M": "Misdemeanor", "I": "Infraction"}


def split_charges(statutes):
    """Split the charges of one arrest into a list.

    In the BPD arrests data, all the charges of an arrest are stored in a
    single cell separated by semicolons (e.g. "211; 1203.2 - F; 11377 (A) - M").

    Parameters
    ----------
    statutes : str or None
        Text with one or more charges separated by ";".

    Returns
    -------
    list of str
        One element per charge, without extra spaces. Returns an empty list
        if `statutes` is missing or empty.
    """
    if statutes is None or pd.isna(statutes):
        return []
    return [charge.strip() for charge in str(statutes).split(";") if charge.strip()]


def classify_charge_level(charge):
    """Classify one charge as felony, misdemeanor or infraction.

    The level is read from the suffix of the charge: "- F" or "(F)" for
    felony, "- M" or "(M)" for misdemeanor and "- I" or "(I)" for infraction.

    Parameters
    ----------
    charge : str
        A single charge, e.g. "11377 (A) - M".

    Returns
    -------
    str
        "Felony", "Misdemeanor", "Infraction", or "Unspecified" if the
        charge has no level suffix.
    """
    if charge is None or pd.isna(charge):
        return "Unspecified"
    match = LEVEL_PATTERN.search(str(charge).strip())
    if match is None:
        return "Unspecified"
    letter = match.group(1) or match.group(2)
    return LEVEL_NAMES[letter]