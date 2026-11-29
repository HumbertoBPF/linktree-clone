import re

from observability.logs import logger

# Matches /link/<uuid> (optional trailing slash)
LINK_ROUTE_PATTERN = re.compile(
    r"^/link/(?P<link_id>[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12})/?$"
)

LOGIN_PATH = "/login"
HEALTH_PATH = "/health"
LINKS_PATH = "/links"
LINK_PATH = "/link"
USER_PATH = "/user"
SIGNUP_PATH = "/signup"
UNKNOWN_PATH = "unknown"

ROUTES = [
    LOGIN_PATH,
    HEALTH_PATH,
    LINKS_PATH,
    LINK_PATH,
    USER_PATH,
    SIGNUP_PATH,
]

def get_normalized_path(path: str) -> str | None:
    normalized_path = path

    # We can fetch (GET), update (PUT), or delete (DELETE) a link through the route /link/{link_id},
    # therefore, we must normalize it as "/link" to avoid high cardinality
    if LINK_ROUTE_PATTERN.match(normalized_path):
        normalized_path = LINK_PATH

    # We check if the normalized path is in the list of routes of our API. Otherwise, we return an unknown
    # path. We do that to prevent adding a high cardinality route in the future and causing metric issues
    if normalized_path in ROUTES:
        return normalized_path

    logger.warning(f"Invalid path: {path}")
    return UNKNOWN_PATH