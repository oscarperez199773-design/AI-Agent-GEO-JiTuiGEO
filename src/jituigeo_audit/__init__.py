"""JiTui GEO Website Readiness & AI Citation Audit Toolkit."""

__version__ = "1.0.0"

from .checker import GeoAuditReport, audit_html, audit_url

__all__ = ["GeoAuditReport", "audit_html", "audit_url", "__version__"]
