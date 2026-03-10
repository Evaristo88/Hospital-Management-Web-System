
DEBUG = True
ALLOWED_HOSTS = ["*"]

# Local development should still preserve secure defaults, but cookies can be non-secure
# only for localhost without TLS.
SESSION_COOKIE_SECURE = False
CSRF_COOKIE_SECURE = False
