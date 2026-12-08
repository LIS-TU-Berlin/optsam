# Configuration file for the Sphinx documentation builder.
#
# This file only contains a selection of the most common options. For a full
# list see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Path setup --------------------------------------------------------------

# If extensions (or modules to document with autodoc) are in another directory,
# add these directories to sys.path here. If the directory is relative to the
# documentation root, use os.path.abspath to make it absolute, like shown here.
#
# import os
# import sys
# sys.path.insert(0, os.path.abspath('.'))

# -- Project information -----------------------------------------------------
import os
import sys
import time

import optsam

project = "OptSam"
copyright = f"{time.localtime().tm_year} LIS lab TU Berlin"
author = "LIS lab TU Berlin, Marc Toussaint"

# The full version, including alpha/beta/rc tags
#release = optsam.__version__

sys.path.insert(0, os.path.abspath(".."))

# -- General configuration ---------------------------------------------------

# Add any Sphinx extension module names here, as strings. They can be
# extensions coming with Sphinx (named 'sphinx.ext.*') or your custom
# ones.
extensions = [
    "sphinx.ext.napoleon",
    "sphinx.ext.autodoc",
    "sphinx.ext.githubpages",
    "sphinx.ext.viewcode",
    "myst_parser",
    "nbsphinx",
]

myst_enable_extensions = ["dollarmath", "amsmath"]

source_suffix = {
    ".md": "markdown",
    ".rst": "restructuredtext",
}

# Add any paths that contain templates here, relative to this directory.
templates_path = ["_templates"]

# List of patterns, relative to source directory, that match files and
# directories to ignore when looking for source files.
# This pattern also affects html_static_path and html_extra_path.
exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

# NbSphinx settings
nbsphinx_execute = 'never'

# Napoleon settings
napoleon_use_ivar = True
napoleon_use_admonition_for_references = True
# See https://github.com/sphinx-doc/sphinx/issues/9119
napoleon_custom_sections = [("Returns", "params_style")]

# -- Options for HTML output -------------------------------------------------

# The theme to use for HTML and HTML Help pages.  See the documentation for
# a list of builtin themes.
#
html_theme = "furo"
html_title = "LIS Optimization & Sampling"
html_baseurl = "https://github.com/LIS-TU-Berlin/optsam"
html_copy_source = False
html_favicon = "_static/img/lis.png"
html_theme_options = {
    "light_logo": "img/lis.png",
    "dark_logo": "img/lis.png",
    "source_repository": "https://github.com/LIS-TU-Berlin/optsam",
    "source_branch": "main",
    "source_directory": "docs/",
}

html_static_path = ["_static"]
html_css_files = []


# -- Fix nbsphinx figure paths -----------------------------------------------
# docs/examples is a symlink to ../examples. nbsphinx refers to extracted
# notebook figures (in _build/doctrees/nbsphinx) by a path relative to the
# notebook, i.e. "../_build/...". Sphinx resolves that path *through* the
# symlink, which ends up outside docs/ ("image file not readable"). Rewriting
# these URIs to be srcdir-absolute ("/_build/...") avoids the symlink.
def _fix_nbsphinx_image_paths(app, doctree):
    from docutils import nodes

    auxdir = getattr(app.env, "nbsphinx_auxdir", None)
    if auxdir is None:
        return
    aux_rel = os.path.relpath(auxdir, app.srcdir)
    doc_dir = os.path.dirname(app.env.docname)
    for node in doctree.findall(nodes.image):
        uri = node["uri"]
        if "://" in uri or uri.startswith(("/", "data:")):
            continue
        path = os.path.normpath(os.path.join(doc_dir, uri))
        if path.startswith(aux_rel + os.sep):
            node["uri"] = "/" + path.replace(os.sep, "/")


def setup(app):
    # run before Sphinx's image collector (priority 500)
    app.connect("doctree-read", _fix_nbsphinx_image_paths, priority=400)
