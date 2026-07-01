from .._lazy import lazy_exports

_EXPORTS = {
    "AniworldSeries": ("aniworld.models.aniworld_to.series", "AniworldSeries"),
    "AniworldSeason": ("aniworld.models.aniworld_to.season", "AniworldSeason"),
    "AniworldEpisode": ("aniworld.models.aniworld_to.episode", "AniworldEpisode"),
    "HanimeTVEpisode": ("aniworld.models.hanime_tv.episode", "HanimeTVEpisode"),
    "HanimeTVSeason": ("aniworld.models.hanime_tv.season", "HanimeTVSeason"),
    "HanimeTVSeries": ("aniworld.models.hanime_tv.series", "HanimeTVSeries"),
    "SerienstreamSeries": ("aniworld.models.s_to.series", "SerienstreamSeries"),
    "SerienstreamSeason": ("aniworld.models.s_to.season", "SerienstreamSeason"),
    "SerienstreamEpisode": ("aniworld.models.s_to.episode", "SerienstreamEpisode"),
    "HiAnimeSeries": ("aniworld.models.hianime_to.series", "HiAnimeSeries"),
    "HiAnimeSeason": ("aniworld.models.hianime_to.season", "HiAnimeSeason"),
    "HiAnimeEpisode": ("aniworld.models.hianime_to.episode", "HiAnimeEpisode"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)
