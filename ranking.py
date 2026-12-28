import pandas as pd


def rank_ski_areas(areas, province=None, max_results=5):

    return_areas: pd.DataFrame = areas.copy()
    if province is not None: return_areas = return_areas.filter(pd.col("province") == province)
    return_areas["visitor_per_km"] = return_areas["overnight_stays"] / return_areas["slope_km"]

    return return_areas.sort_values(by="visitor_per_km")