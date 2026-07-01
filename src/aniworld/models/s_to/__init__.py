from ..._lazy import lazy_exports

_EXPORTS = {
    "SerienstreamSeries": ("aniworld.models.s_to.series", "SerienstreamSeries"),
    "SerienstreamSeason": ("aniworld.models.s_to.season", "SerienstreamSeason"),
    "SerienstreamEpisode": ("aniworld.models.s_to.episode", "SerienstreamEpisode"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)
