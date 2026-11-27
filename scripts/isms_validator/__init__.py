"""Validation tooling for the Vardhaka Pay ISMS repository.

The ISMS is plain markdown. This package reads those documents and checks
that they are complete and consistent with each other, so that problems are
found automatically on every change instead of by hand before an audit.

Only the Python standard library is used, so it runs anywhere Python 3.9+
is installed, including GitHub Actions.
"""

__version__ = "1.0.0"
