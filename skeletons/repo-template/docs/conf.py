project = "{{PROJECT_NAME}}"
extensions = [
    "myst_parser",
    "sphinx.ext.autodoc",
    "sphinx.ext.napoleon",
    "sphinx.ext.viewcode",
]
myst_heading_anchors = 3
html_theme = "sphinx_rtd_theme"
# Project records live in project/, so nothing here needs excluding but the build.
exclude_patterns = ["_build"]
