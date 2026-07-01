try:
    from ...config import GLOBAL_SESSION, logger
except ImportError:
    from aniworld.config import GLOBAL_SESSION, logger


DOMAIN_CHECK_URL = "https://raw.githubusercontent.com/Yezun-hikari/new-domain-check/refs/heads/main/monitors/megakino/domain.txt"


def get_megakino_urls():
    try:
        return GLOBAL_SESSION.get(DOMAIN_CHECK_URL, timeout=5).text.splitlines()
    except Exception as exc:
        logger.warning("Could not fetch Megakino domain list: %s", exc)
        return []


if __name__ == "__main__":
    print(get_megakino_urls())
