"""Sphinx configuration of the aiida-eonclient documentation."""

from importlib.metadata import version as installed_version

project = "aiida-eonclient"
author = "Rohit Goswami"
copyright = f"2021, {author}"
release = installed_version(project)
version = ".".join(release.split(".")[:2])

extensions = ["myst_parser"]

html_theme = "sphinx_rtd_theme"
html_baseurl = "https://aiida-eonclient.readthedocs.io/"
html_extra_path = ["robots.txt", "llms.txt"]
