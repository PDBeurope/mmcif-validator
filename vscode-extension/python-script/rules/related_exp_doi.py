"""DOI whitelist/blacklist for pdbx_related_exp_data_set (DepUI DAOTHER-9468 / DAOTHER-9600).

Kept as a local copy so the standalone validator does not import DepUI.
"""

RELATED_EXP_DOI_MESSAGE = (
    'The DOI should start with "10" and follow the proper format '
    "(e.g., 10.15785/SBGRID/xxxx), directing to the raw experimental data "
    "resource (not the publication DOI)."
)

RELATED_EXP_DOI_WHITELIST = {
    "10.18430/": "Integrated Resource for Reproducibility in Macromolecular Crystallography",
    "10.5281/": "Zenodo",
    "10.15785/": "SBGrid Data Bank",
    "10.11577/": "CXIDB",
    "10.6019/": "EMPIAR",
    "10.18150/": "MX-RDR (Macromolecular Xtallography Raw Data Repository)",
    "10.15151/ESRF-DC-": "ESRF Data Portal",
    "10.23729/": "Etsin",
    "10.16907/": "PSI Public Data Repository",
    "10.1107/": "International Union of Crystallography",
    "10.21252/": "Keele Data Repository",
    "10.15127/": "Manchester eScholar Services",
    "10.48391/": "MAXIV Public Data Repository",
    "10.3929/": "ETH Zurich Research Collection",
    "10.51093/": "Xtal Raw Data Archive",
    "10.17863/": "Apollo - University of Cambridge Repository",
    "10.25439/": "RMIT University Figshare",
    "10.17632/": "Mendeley Data",
    "10.5061/": "DRYAD Database",
    "10.25781/": "KAUST Repository",
}

RELATED_EXP_DOI_BLACKLIST = (
    "10.1002/",
    "10.1016/",
    "10.1021/",
    "10.1038/",
    "10.1042/",
    "10.1073/",
    "10.1074/",
    "10.1093/",
    "10.1101/",
    "10.1126/",
    "10.1186/",
    "10.14264/",
    "10.15252/",
    "10.22003/",
    "10.2210/",
    "10.7554/",
)

_EMPTY_DOI_VALUES = frozenset(("", ".", "?", None))
_DOI_URL_PREFIXES = (
    "https://doi.org/",
    "http://doi.org/",
    "https://dx.doi.org/",
    "http://dx.doi.org/",
    "doi:",
)
_WHITELIST_PREFIXES = tuple(sorted(RELATED_EXP_DOI_WHITELIST, key=len, reverse=True))
_BLACKLIST_PREFIXES = tuple(sorted(RELATED_EXP_DOI_BLACKLIST, key=len, reverse=True))


def normalize_related_exp_doi(value):
    if value in _EMPTY_DOI_VALUES:
        return ""
    doi = str(value).strip()
    if doi in _EMPTY_DOI_VALUES:
        return ""
    lower = doi.lower()
    for prefix in _DOI_URL_PREFIXES:
        if lower.startswith(prefix):
            doi = doi[len(prefix) :].strip()
            break
    return doi


def whitelist_resource_for_doi(value):
    doi = normalize_related_exp_doi(value)
    if not doi:
        return ""
    lower = doi.lower()
    for prefix in _WHITELIST_PREFIXES:
        if lower.startswith(prefix.lower()):
            return RELATED_EXP_DOI_WHITELIST[prefix]
    return ""


def is_blacklisted_related_exp_doi(value):
    doi = normalize_related_exp_doi(value)
    if not doi:
        return False
    lower = doi.lower()
    return any(lower.startswith(prefix.lower()) for prefix in _BLACKLIST_PREFIXES)


def classify_related_exp_doi(value):
    """Return (severity, resource_name) where severity is empty|error|warning|ok."""
    doi = normalize_related_exp_doi(value)
    if not doi:
        return "empty", ""
    if is_blacklisted_related_exp_doi(doi):
        return "error", ""
    resource_name = whitelist_resource_for_doi(doi)
    if resource_name:
        return "ok", resource_name
    return "warning", ""
