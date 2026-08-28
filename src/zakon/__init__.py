# Zakon — Forensic civil and regulatory review and output.
# © 2026 Strategos Pty Ltd. All rights reserved.
# Aut Viam Inveniam Aut Faciam

try:
    from zakon_zulu import *  # noqa: F401, F403
    from zakon_zulu import __version__  # noqa: F401
except ImportError:
    raise ImportError(
        "zakon requires zakon-zulu. "
        "Install with: pip install zakon-zulu"
    )
