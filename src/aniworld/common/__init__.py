from .._lazy import lazy_exports

_EXPORTS = {
    "fetch_github_asset_urls": ("aniworld.common.common", "fetch_github_asset_urls"),
    "get_latest_github_release": (
        "aniworld.common.common",
        "get_latest_github_release",
    ),
    "unzip": ("aniworld.common.common", "unzip"),
}

__all__, __getattr__, __dir__ = lazy_exports(globals(), _EXPORTS)
