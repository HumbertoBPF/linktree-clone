import pytest

from utils.metrics import get_normalized_path, LOGIN_PATH, HEALTH_PATH, LINKS_PATH, LINK_PATH, USER_PATH, SIGNUP_PATH, \
    UNKNOWN_PATH


@pytest.mark.parametrize(
    ("raw_path", "expected_path"),
    [
        # 1. Exact matches for static routes
        (LOGIN_PATH, LOGIN_PATH),
        (HEALTH_PATH, HEALTH_PATH),
        (LINKS_PATH, LINKS_PATH),
        (LINK_PATH, LINK_PATH),
        (USER_PATH, USER_PATH),
        (SIGNUP_PATH, SIGNUP_PATH),

        # 2. Valid /link/<uuid> patterns (normalizes to /link)
        ("/link/123e4567-e89b-12d3-a456-426614174000", LINK_PATH),
        ("/link/123e4567-e89b-12d3-a456-426614174000/", LINK_PATH),  # Trailing slash
        ("/link/123E4567-E89B-12D3-A456-426614174000", LINK_PATH),  # Uppercase hex
        ("/link/00000000-0000-0000-0000-000000000000", LINK_PATH),  # Nil UUID
        ("/link/ffffffff-ffff-ffff-ffff-ffffffffffff", LINK_PATH),  # Max UUID

        # 3. Malformed /link/<uuid> patterns (should fall back to "unknown")
        ("/link/", UNKNOWN_PATH),
        ("/link/not-a-uuid", UNKNOWN_PATH),
        ("/link/123e4567-e89b-12d3-a456-42661417400", UNKNOWN_PATH),   # Too short (35 chars)
        ("/link/123e4567-e89b-12d3-a456-4266141740000", UNKNOWN_PATH), # Too long (37 chars)
        ("/link/123g4567-e89b-12d3-a456-426614174000", UNKNOWN_PATH),  # Non-hex char 'g'
        ("/link/123e4567e89b12d3a456426614174000", UNKNOWN_PATH),      # Missing hyphens
        ("/link/123e4567-e89b-12d3-a456-426614174000/stats", UNKNOWN_PATH),  # Extra sub-path
        ("/api/link/123e4567-e89b-12d3-a456-426614174000", UNKNOWN_PATH),    # Extra prefix
        ("/LINK/123e4567-e89b-12d3-a456-426614174000", UNKNOWN_PATH),  # Uppercase /LINK prefix

        # 4. Unregistered routes & edge cases (prevents metric cardinality explosion)
        ("/", UNKNOWN_PATH),
        ("", UNKNOWN_PATH),
        ("/login/", UNKNOWN_PATH),  # Trailing slash on static route
        ("/admin", UNKNOWN_PATH),
        ("/user/123", UNKNOWN_PATH),
        ("/link/123e4567-e89b-12d3-a456-426614174000?foo=bar", UNKNOWN_PATH),  # Query string
    ],
)
def test_get_normalized_path(raw_path: str, expected_path: str) -> None:
    assert get_normalized_path(raw_path) == expected_path