from ..._lazy import lazy_exports

_EXPORTS = {
    "HiAnimeSeries": ("aniworld.models.hianime_to.series", "HiAnimeSeries"),
    "HiAnimeSeason": ("aniworld.models.hianime_to.season", "HiAnimeSeason"),
    "HiAnimeEpisode": ("aniworld.models.hianime_to.episode", "HiAnimeEpisode"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)
