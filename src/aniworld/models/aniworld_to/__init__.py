from ..._lazy import lazy_exports

_EXPORTS = {
    "AniworldSeries": ("aniworld.models.aniworld_to.series", "AniworldSeries"),
    "AniworldSeason": ("aniworld.models.aniworld_to.season", "AniworldSeason"),
    "AniworldEpisode": ("aniworld.models.aniworld_to.episode", "AniworldEpisode"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)
