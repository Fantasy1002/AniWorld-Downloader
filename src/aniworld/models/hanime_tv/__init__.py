from ..._lazy import lazy_exports

_EXPORTS = {
    "HanimeTVEpisode": ("aniworld.models.hanime_tv.episode", "HanimeTVEpisode"),
    "HanimeTVSeason": ("aniworld.models.hanime_tv.season", "HanimeTVSeason"),
    "HanimeTVSeries": ("aniworld.models.hanime_tv.series", "HanimeTVSeries"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)
