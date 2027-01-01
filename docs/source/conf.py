# Configuration file for the Sphinx documentation builder.

# -- Project information
import os
import sys
import urllib.parse as urlparse
import gitinfo

project = 'FIRST Tech Challenge Docs'
copyright = 'FIRST'
author = 'FIRST Tech Challenge'
license = 'BSD 3-Clause'

release = '0.3'
version = '0.3.0'
# -- General configuration

extensions = [
    'javasphinx',
    'sphinx.ext.autodoc',
    'sphinx.ext.autosectionlabel',
    'sphinx.ext.autosummary',
    'sphinx.ext.doctest',
    'sphinx.ext.duration',
    'sphinx.ext.intersphinx',
    'sphinx.ext.todo',
    'sphinx_design',
    'sphinx_rtd_dark_mode',
    'sphinxcontrib.googleanalytics',
    'sphinxcontrib.cookiebanner',
    'sphinxcontrib.mermaid',
    'hoverxref.extension',
    "sphinxext.rediraffe",
    'notfound.extension',
    "ftcdocs_linkcheckdiff",
]

# Options for HoverXRef extension

hoverxref_roles = ['term']

hoverxref_role_types = {
    'term': 'tooltip'
}

# This project is hosted on Read the Docs for Business (readthedocs.com),
# not the free community platform (readthedocs.org), behind the custom
# domain ftc-docs.firstinspires.org. hoverxref defaults to querying the
# community embed API, which has no record of this project, so every
# tooltip AJAX call fails silently and the tooltip is stuck on "Loading..."
# forever (the bundled hoverxref.js has no error handler to show a failure
# state). Point it at the Business API host instead.
hoverxref_api_host = 'https://readthedocs.com'

autosectionlabel_prefix_document = True
default_dark_mode = False
todo_include_todos = False

# Configure Google Analytics, Disabled by default
googleanalytics_enabled = False

intersphinx_mapping = {
    'python': ('https://docs.python.org/3/', None),
    'sphinx': ('https://www.sphinx-doc.org/en/master/', None),
}
intersphinx_disabled_domains = ['std']

javadoc_url_map = {
    'org.firstinspires.ftc.ftccommon': ('https://javadoc.io/static/org.firstinspires.ftc/FtcCommon/9.2.0/', 'javadoc'),
    'org.firstinspires.ftc.hardware': ('https://javadoc.io/static/org.firstinspires.ftc/Hardware/9.2.0/', 'javadoc'),
    'org.firstinspires.ftc.inspection': ('https://javadoc.io/static/org.firstinspires.ftc/Inspection/9.2.0/', 'javadoc'),
    'org.firstinspires.ftc.onbotjava': ('https://javadoc.io/static/org.firstinspires.ftc/OnBotJava/9.2.0/', 'javadoc'),
    'org.firstinspires.ftc.robotcore': ('https://javadoc.io/static/org.firstinspires.ftc/RobotCore/9.2.0/', 'javadoc'),
    'org.firstinspires.ftc.vision': ('https://javadoc.io/static/org.firstinspires.ftc/Vision/9.2.0/', 'javadoc'),
}

templates_path = ['_templates']

# The booklet source files exist only as LaTeX entry points (see the
# BOOKLETS_BUILD block below). Their toctrees are wrapped in ".. only:: latex",
# but that does not stop Sphinx from registering them: toctrees are read into
# the environment at read time and "only" is evaluated later. In an HTML build
# those toctrees therefore claim pages such as apriltag-intro and
# visionportal_camera_controls as booklet children, which detaches them from
# the main navigation and collapses their section in the sidebar. Excluding the
# booklet sources from non-booklet builds keeps the real nav parents intact.
# booklets/index.rst is kept: it is linked from the main toctree and only
# points at externally hosted PDFs.
if os.environ.get("BOOKLETS_BUILD") != "true":
    exclude_patterns = [
        'booklets/advanced.rst',
        'booklets/apriltags.rst',
        'booklets/control_system.rst',
        'booklets/sdk.rst',
        'booklets/wiring_guide.rst',
    ]

# Image Checker Configuration

IMAGE_SIZE_EXCLUSIONS = ["source/control_hard_compon/rc_components/images/A1.svg",
                        "source/control_hard_compon/rc_components/images/B1.svg",
                        "source/control_hard_compon/rc_components/images/A2.svg",
                        "source/control_hard_compon/rc_components/images/B2.svg",
                        "source/control_hard_compon/ds_components/images/C1.svg",]

# Specify the master doc file, AKA our homepage
master_doc = "index"

# FTCLIVE_BUILD produces a small, self-contained HTML site for volunteers
# (e.g. to bundle with FTC Live). volunteer_docs/index.rst is the root,
# and only the pages volunteers need are built; everything else is left out via
# include_patterns. Run it with "make ftc-live-html".
#
# The glossary is not part of the subset (it links to most of the site), so the
# :term: role is rendered as plain text in this build (see setup() below).
# Redirects are disabled because their targets are mostly outside the subset.
if os.environ.get("FTCLIVE_BUILD") == "true":
    master_doc = "volunteer_docs/index"
    include_patterns = [
        "persona_pages/volunteer/**",
        "volunteer_docs/**",
        "event_streaming/**",
        "control_system_troubleshooting/**",
    ]
    extensions.remove("sphinxext.rediraffe")
    # Lets content differ in this build with ".. only:: ftclive" and
    # ".. only:: not ftclive".
    tags.add("ftclive")
else:
    # volunteer_docs/index.rst is only the root of the volunteer build; keep it
    # out of the main site and the booklets.
    exclude_patterns = list(globals().get("exclude_patterns", [])) + [
        "volunteer_docs/index.rst",
    ]

output_name = 'ftcdocs'

# -- Options for HTML output

html_theme = 'sphinx_rtd_theme'

# Add any paths that contain custom static files (such as style sheets) here,
# relative to this directory. They are copied after the builtin static files,
# so a file named "default.css" will overwrite the builtin "default.css".
html_static_path = ["_static"]

# Sidebar logo. The sidebar is white (matching the firstinspires.org header), so
# this is the lockup with the ink *FIRST* wordmark. Dark mode needs the white
# wordmark instead; `_templates/layout.html` emits both and ftc-rtd.css picks
# one, so its counterpart lives beside this file as
# _static/ftc-logo-horz-ondark.png.
html_logo = "_static/ftc-logo-horz-onlight.png"

# URL favicon
html_favicon = "assets/FIRSTicon_RGB_withTM.ico"


# Credit: https://github.com/wpilibsuite/frc-docs/blob/main/source/conf.py
# -- Options for latex generation --------------------------------------------

latex_engine = "xelatex"

latex_logo = "assets/Latex_Logo_FTC.png"

latex_additional_files = ["assets/Latex_Footer_FTC.png", "_static/RTX.png", 'assets/FTC_Evergreen_Title.pdf']

# Disable xindy support
# See: https://github.com/readthedocs/readthedocs.org/issues/5476
latex_use_xindy = False

gitInfo = gitinfo.get_git_info(dir="../../.")
gitInfo = {'commit': "N/A", 'refs': 'N/A', 'author_date': 'N/A', 'author': 'N/A'} if gitInfo==None else gitInfo

latex_elements = {
    "papersize": "letterpaper",
    'classoptions':',openany',
    "fontpkg": r"""
        \setmainfont{Roboto}
        \setsansfont{Roboto}
        \setmonofont{DejaVu Sans Mono}
    """,
    'passoptionstopackages': r"""
        \PassOptionsToPackage{letterpaper,portrait,includehead=true,includefoot=true,left=0.5in,right=0.5in,top=0.9in,bottom=3in,footskip=12.4pt,headsep=25pt,}{geometry}
        \usepackage{titling}
        """,
    "preamble": r"""
        \usepackage{fancyhdr}
        \usepackage{color}
        \usepackage{eso-pic}
        \usepackage{titlesec}
        \usepackage[datesep=/,style=ddmmyyyy]{datetime2}

        \titleformat
            {\chapter} % command
            [display] % shape
            {\bfseries\Large\itshape} % format
            {Chapter \thechapter} % label
            {0ex} % sep
            {
                \vspace*{-1ex}
                \textcolor[rgb]{.96, .49, .15}{\rule{\textwidth}{3pt}}
                \vspace{1ex}
            } % before-code
            [
            ] % after-code

        \setlength{\footskip}{36pt}
        \setlength{\headheight}{45pt}  % Increase header height slightly more
        \setlength{\topmargin}{-20pt}  % Adjust top margin to avoid content being cut off
        \setlength{\headsep}{10pt}     % Increase space between header and body text

        \makeatletter
            \fancypagestyle{normal}{
                \fancyhf{} % Clear header and footer
                \fancyfoot[LE]{{
                        \vspace{-5mm}
                        \includegraphics[scale=0.75]{Latex_Footer_FTC.png}
                }}
                \fancyfoot[RE]{\py@HeaderFamily \py@release \hspace{4mm} \today}
                \fancyfoot[LO]{\py@HeaderFamily \textbf{Gracious Professionalism\textsuperscript{®}} - 
                    \textcolor[rgb]{.96, .49, .15}{\small{“Doing your best work while treating others with respect and kindness - It’s what makes FIRST\textsuperscript{®}, first.”}}
                }

                % Single-line header layout
                \fancyhead[C]{\makebox[\textwidth]{%
                    \py@HeaderFamily FTC Docs % Left (document name)
                    \hfill \@title, \thepage % Right (doc name & page number)
                }}

            }

            \fancypagestyle{plain}{
                \fancyhf{}
                \fancyfoot[LE]{{
                        \vspace{-5mm}
                        \includegraphics[scale=0.75]{Latex_Footer_FTC.png}
                }}
                \fancyfoot[RE]{\py@HeaderFamily \py@release \hspace{4mm} \today}
                \fancyfoot[LO]{\py@HeaderFamily \textbf{Gracious Professionalism\textsuperscript{®}} - 
                    \textcolor[rgb]{.96, .49, .15}{\small{“Doing your best work while treating others with respect and kindness - It’s what makes FIRST\textsuperscript{®}, first.”}}
                }

                % Ensure same header format for plain pages
                \fancyhead[C]{\makebox[\textwidth]{%
                    \py@HeaderFamily FTC Docs
                    \hfill \@title, \thepage
                }}
            }
        \makeatother

	""",
    "maketitle": r"""
        \newgeometry{left=0.5in,
            right=0.5in,
            top=0.5in,
            bottom=0.5in}
        \definecolor{customTitleColor}{RGB}{223,131,68}
        \pagenumbering{Roman}
        \begin{titlepage}

            \AddToShipoutPictureBG*{\includegraphics[width=\paperwidth,height=\paperheight]{FTC_Evergreen_Title.pdf}}
            \vspace*{100mm}
            \begin{flushright}
                \begin{center}
                    {\fontsize{40pt}{48pt}\selectfont \textbf{\textcolor{customTitleColor}{\thetitle}}}
                    \\
                    \vspace{4mm}
                    \textbf{\Large {\emph{FIRST} Tech Challenge Documentation}}
                    \vspace*{\fill}
                \end{center}
            \end{flushright}
        \end{titlepage}
	
        \newpage
        \vspace*{5mm}
        \textbf{\Large{Sponsor Thank You}}
        \indent Thank you to our generous sponsors for your continued support of the \emph{FIRST} Tech Challenge! 
        \vspace{50mm}
        \begin{figure}[!h]
            \begin{center}
                \includegraphics[scale=0.8]{RTX.png}
            \end{center}
        \end{figure}
        \restoregeometry
        \newgeometry{left=0.5in,
            right=0.5in,
            top=0.6in,
            bottom=1in}
    """,
    'atendofbody': rf"""
            \newpage
            \chapter{{Version Information}}
            \large \textbf{{Author:}} \theauthor
            \\
            \large \textbf{{Version:}} {release}
            \\
            \large \textbf{{Release Date:}} \today
            \\
            \large \textbf{{Generation Time:}} \DTMcurrenttime
            \\
            \large \textbf{{License:}} {license}
            \\
            \large \textbf{{Git Hash: }} {gitInfo['commit']}
            
        """,
    "printindex": r"\footnotesize\raggedright\printindex",
}

suppress_warnings = ["epub.unknown_project_files"]

sphinx_tabs_valid_builders = ["epub", "linkcheck"]

# -- Options for EPUB output
epub_show_urls = 'footnote'

# Specify a standard user agent, as Sphinx default is blocked on some sites
user_agent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/108.0.0.0 Safari/537.36"

# Add a timeout to linkcheck to prevent check from simply hanging on poor websites

linkcheck_timeout = 60

# Retry once on a transient failure (dropped connection, momentary 5xx) before
# reporting a link broken. Does not apply to 429s, which are handled by the
# rate-limit backoff below.

linkcheck_retries = 2

# Sphinx backs off with exponential delay (starting at 60s, doubling each
# attempt) when a server responds 429, up to this cap, before giving up and
# reporting the link broken. The default (300s) means a single domain that
# keeps returning 429 can burn up to ~12 minutes of build time (60+120+240+300)
# before Sphinx gives up on it. Domains confirmed to hard-block CI IPs
# regardless of backoff belong in linkcheck_ignore below instead of relying on
# this timeout; this cap just limits the damage from the next one we haven't
# identified yet.

linkcheck_rate_limit_timeout = 90.0

# Configure linkcheck errors

linkcheckdiff_errors = set(['broken'])

# Change request header to avoid timeout errors with SOLIDWORKS/Autodesk because they are great like that

linkcheck_request_headers = {
    "https://www.autodesk.com/": {
        "Origin": "https://www.autodesk.com",
        "Referer": "https://www.autodesk.com/",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/113.0.0.0 Safari/537.36",
        "Accept-Language": "en-us,en;q=0.5",
        "Accept-Encoding": "gzip,deflate",
        "Accept-Charset": "ISO-8859-1,utf-8;q=0.7,*;q=0.7",
    },
    "*": {
        "Accept": "text/html,application/xhtml+xml",
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/119.0.0.0 Safari/537.36",
        "Accept-Language": "en-US,en;q=0.9",
        "Referer": "https://www.google.com/",
        "Accept-Encoding": "gzip, deflate",
    },
}

linkcheck_allowed_redirects = {
    r'https://ftc-docs\.firstinspires\.org/.*': r'https://ftc-docs\.firstinspires\.org/en/latest/.*'
}

# Firstinspires redirects to login and break our link checker :)
# ftc-ml.firstinspires.org does a redirect that linkcheck hates.
# GitHub links with Javascript Anchors cannot be detected by linkcheck
# Solidworks returns 403 errors on too many web pages. Thanks, buddy.
# As of 7/13/23, april.eecs.umich.edu has an expired certificate
#
# AndyMark, Pitsco, Studica, and RCMart (confirmed 7/2026) all return HTTP 403
# or 429 to a single, isolated request from CI IP ranges regardless of user
# agent or retry/backoff -- this is IP-reputation-based blocking, not a
# request-volume rate limit, so no amount of waiting resolves it. Without
# this, each link burns the full linkcheck_rate_limit_timeout backoff every
# run before being marked broken.
# docutils.sourceforge.io and www.w3.org (confirmed 7/2026) return HTTP 403 to
# a plain curl with a browser User-Agent every time -- SourceForge and W3C
# both aggressively block automated/CI traffic on these doc pages.
# github.com/join (the account-signup page) is blocked from automated
# checkers the same way; other github.com links are still checked normally.
#
# AndyMark and Pitsco (confirmed 7/2026) return HTTP 429 to a single, isolated
# request from CI IP ranges regardless of user agent or retry/backoff -- this
# is IP-reputation-based blocking, not a request-volume rate limit, so no
# amount of waiting resolves it. Without this, each link burns the full
# linkcheck_rate_limit_timeout backoff every run before being marked broken.
# www.otterbox.com (confirmed 7/2026) 429s every request from CI IP ranges and
# keeps resending a fresh Retry-After on each retry, so Sphinx's rate-limit
# backoff never hits linkcheck_rate_limit_timeout and just sleeps indefinitely
# -- one PR run spent 31 minutes retrying this single link before eventually
# succeeding. Not reproducible from a non-CI IP (resolves instantly there),
# confirming this is IP-reputation blocking, not a real outage.
# helpdeskgeek.com (confirmed 7/2026) 403s every request from CI IP ranges.
# The exact headers already sent by linkcheck_request_headers below (User-Agent,
# Accept, Accept-Language, Referer, Accept-Encoding) are sufficient to get a
# 200 from a non-CI IP, so this isn't a missing-header problem -- it's the
# same CI-IP-reputation blocking as the entries above.
# www.digikey.com (confirmed 9/2026) 403s a single, isolated request even with
# the full browser User-Agent/Accept/Accept-Language headers set above -- this
# is the same e-commerce WAF pattern as AndyMark/Pitsco/RCMart above, not a
# real outage or a missing header.
# www.ptc.com (confirmed 9/2026) aborts the TLS connection outright
# (RemoteDisconnected) for Sphinx's linkcheck client on some pages, while the
# identical URL loads fine via curl/a real browser -- a TLS-fingerprint-based
# bot block that no request header can work around.
# medium.com (confirmed 9/2026) intermittently 403s linkcheck's requests to
# article pages while the same URL loads fine via curl/a real browser --
# Medium's well-known bot/scraper detection, not a real outage.
# www.hp.com (confirmed 9/2026) hangs for 20-45+ seconds and then drops the
# connection outright for both product pages linked in the docs, even with
# the dedicated Origin/Referer/User-Agent headers previously set for this
# domain in linkcheck_request_headers above -- same IP-reputation-blocking
# signature as otterbox.com above, just manifesting as a connection reset
# instead of a 429. Since the per-domain headers no longer help, they've
# been removed from linkcheck_request_headers; www.dell.com's equivalent
# example links are already ignored below for the same reason.
# store.ctr-electronics.com, www.harfington.com, www.helidirect.com,
# rcdrone.top, and limelightvision.io (confirmed 12/2026) intermittently 429
# linkcheck's requests from CI -- one PR run backed off 91 times across these
# five sites, while a later run was not rate limited at all.
# www.bioliteenergy.com (confirmed 1/2027) does the same: one PR run spent over
# an hour retrying this single link. linkcheck_rate_limit_timeout does not cap
# these waits, because Sphinx ignores it when a 429 includes a Retry-After.

linkcheck_ignore = [
   r'https://my.firstinspires.org/Dashboard/',
   "https://ftc-ml.firstinspires.org",
   r'https://github.com/.*#',
   r'https://github.com/join',
   r'https://wiki.dfrobot.com/.*#',
   r'https://www.solidworks.com/',
   r'https://sketchup.com/',
   r'https://eduspace.3ds.com/',
   r'https://www.dell.com/',
   r'https://april.eecs.umich.edu/',
   r'https://www.autodesk.com/',
   r'https://knowledge.autodesk.com/',
   r'https://www.andymark.com/',
   r'https://www.pitsco.com/',
   r'https://www.studica.com/',
   r'https://www.rcmart.com/',
   r'https://www.otterbox.com/',
   r'https://helpdeskgeek.com/',
   r'https://docutils\.sourceforge\.io/',
   r'https://www\.w3\.org/WAI/',
   r'https://www.3dflow.net/',
   r'https://stackoverflow.com',
   r'http://192.168.43.1',
   r'http://192.168.49.1',
   r'https://javadoc.io/doc/org.firstinspires.ftc/',
   r"https://www\.gnu\.org(?:/.*)?",
   r'https://www\.digikey\.com/',
   r'https://www\.ptc\.com/',
   r'https://medium\.com/',
   r'https://www\.hp\.com/',
   r'https://store\.ctr-electronics\.com/',
   r'https://www\.harfington\.com/',
   r'https://www\.helidirect\.com/',
   r'https://rcdrone\.top/',
   r'https://limelightvision\.io/',
   r'https://www\.bioliteenergy\.com/',
]

latex_documents = [
    (master_doc, output_name + '.tex', project, author, "manual"),
]

if(os.environ.get("BOOKLETS_BUILD") == "true"):
    print('Building booklets')
    latex_documents = [
        ('contrib/index', "contrib.tex", "Contributing to FTC Docs", author, "manual"), # Contributing
        ('programming_resources/index', "prgrm_res.tex", "FTC Programming Resources", author, "manual"), # Programming Resources
        ('programming_resources/android_studio_java/Android-Studio-Tutorial', 'android_studios.tex', 'Android Studio Guide', author, "manual"), # Android Studio
        ('programming_resources/onbot_java/OnBot-Java-Tutorial', "onbot_java.tex", 'OnBot Java Guide', author, "manual"), # OnBot Java
        ('programming_resources/blocks/Blocks-Tutorial', "blocks.tex", 'Blocks Guide', author, "manual"), # Blocks
        ('booklets/apriltags', "april_tags.tex", 'April Tags Guide', author, "manual"), # April Tags
        ('booklets/control_system', "control_system.tex", 'Control System Guide', author, "manual"), # Control System
        ('booklets/advanced', "advanced.tex", 'Advanced Topics, Programming Resources', author, "manual"), # Advanced Topics
        ('booklets/sdk', "sdk.tex", 'SDK Guide', author, "manual"), # SDK
        ('robot_building/rev/PowerPlay/part1/index', "rob_building_rev_p1.tex", 'Part 1 - Basic \'Bot Guide for REV', author, "manual"), # REV Bot Building Power Play P1
        ('manufacturing/3d_printing/index', '3d_printing.tex', '3D Printing Guide', author, "manual"), # 3D Printing
        ('hardware_and_software_configuration/configuring/managing_esd/managing-esd', 'esd.tex', 'Managing Electrostatic Discharge', author, "manual"), # ESD
        ('booklets/wiring_guide', 'wiring_guide.tex', 'Robot Wiring Guide', author, "manual"), # Robot Wiring Guide
    ]

# Roboto is the typeface used across firstinspires.org. This is the same axis
# request the site makes -- the full 100..900 variable range rather than a set
# of discrete weights, so intermediate weights (the skin uses 600 for eyebrows
# and in-body links, as the site does) render at their true weight instead of
# being rounded up to 700. It also arrives as one variable font file rather
# than one file per weight.
#
# `display=swap` rather than the site's `display=block`: a docs page should
# render its text in the fallback immediately instead of holding it invisible
# while the font loads. ftc-rtd.css falls back to Helvetica/Arial, so an
# offline build still renders correctly.
ROBOTO_HREF = (
    "https://fonts.googleapis.com/css2"
    "?family=Roboto:ital,wght@0,100..900;1,100..900"
    "&display=swap"
)


def setup(app):
    app.add_css_file(ROBOTO_HREF)
    # priority 900 puts the skin after every other stylesheet in <head>.
    # sphinx_design and sphinx_rtd_dark_mode add theirs via `html_css_files`,
    # which Sphinx emits at priority 800, so at the default priority (500) the
    # skin would lose every same-specificity contest against
    # `dark_mode_css/dark.css`.
    app.add_css_file("css/ftc-rtd.css", priority=900)
    #app.add_css_file("css/ftc-rtl.css")
    app.add_js_file("js/external-links-new-tab.js")
    app.add_js_file("js/adjust-css-vars.js")

    if os.environ.get("FTCLIVE_BUILD") == "true":
        from docutils import nodes
        from sphinx.util.nodes import split_explicit_title

        def plain_term_role(name, rawtext, text, lineno, inliner,
                            options=None, content=None):
            # "text <target>" -> "text"; a bare term renders as itself.
            _, title, _ = split_explicit_title(text)
            return [nodes.inline(rawtext, title)], []

        app.add_role_to_domain("std", "term", plain_term_role, override=True)

        # Sphinx resolves :doc:/:ref: references before it prunes ".. only::"
        # blocks, so a link inside a non-matching block still warns about its
        # missing target. Prune them as soon as each document is read instead.
        from sphinx import addnodes

        def prune_only_nodes(app, doctree):
            for node in list(doctree.findall(addnodes.only)):
                if app.builder.tags.eval_condition(node["expr"]):
                    node.replace_self(node.children)
                else:
                    node.parent.remove(node)

        app.connect("doctree-read", prune_only_nodes)

        # Pages that exist in the source tree but are left out of this build
        # (see include_patterns) still get linked from the pages that are in it.
        # Point those links at the live site instead of leaving them dead. A
        # target that is not in the source tree at all (a typo) is not touched,
        # so it still warns.
        import posixpath
        from pathlib import Path
        from docutils.nodes import make_id

        def docname_join(basedocname, docname):
            # Same rule as Sphinx's :doc: role: absolute ("/x") or relative to
            # the directory of the referencing document.
            return posixpath.normpath(
                posixpath.join("/" + basedocname, "..", docname))[1:]

        live_docs_url = "https://ftc-docs.firstinspires.org/en/latest"

        def doc_title(docname):
            # First "====" underlined title of the source file.
            lines = (Path(app.srcdir) / f"{docname}.rst").read_text(
                encoding="utf-8").splitlines()
            for text, rule in zip(lines, lines[1:]):
                if text.strip() and rule.strip() and set(rule.strip()) == {"="}:
                    return text.strip()
            return docname

        def link_to_live_site(app, env, node, contnode):
            if node.get("refdomain") != "std":
                return None
            kind, target = node["reftype"], node["reftarget"]
            anchor, title = "", None
            if kind == "doc":
                docname = docname_join(node["refdoc"], target)
                if not node.get("refexplicit"):
                    title = doc_title(docname) if (Path(app.srcdir) /
                                                   f"{docname}.rst").exists() else None
            elif kind == "ref" and ":" in target:
                # autosectionlabel labels are "<docname>:<section title>".
                docname, section = target.split(":", 1)
                anchor = "#" + make_id(section)
            else:
                return None
            if docname in env.found_docs:
                return None
            if not (Path(app.srcdir) / f"{docname}.rst").exists():
                return None
            ref = nodes.reference("", "", internal=False,
                                  refuri=f"{live_docs_url}/{docname}.html{anchor}")
            ref.append(nodes.inline(title, title) if title else contnode)
            return ref

        app.connect("missing-reference", link_to_live_site)

        # On the main site the Control System Troubleshooting Guide already has
        # a parent (the "Guides" toctree), so the Control System Advisor page
        # only links to it. This build has no "Guides", so nest the guide under
        # the advisor page here instead.
        def nest_troubleshooting_under_csa(app, docname, source):
            if docname == "volunteer_docs/control_system_advisor/index":
                source[0] += (
                    "\n.. toctree::\n"
                    "   :maxdepth: 1\n"
                    "   :hidden:\n\n"
                    "   Control System Troubleshooting Guide "
                    "</control_system_troubleshooting/index>\n"
                )

        app.connect("source-read", nest_troubleshooting_under_csa)

        # The bundle's front page is volunteer_docs/index.html. Give the bundle
        # a root index.html that redirects to it, so it opens at its root URL.
        def write_root_redirect(app, exception):
            if exception is not None or app.builder.format != "html":
                return
            target = f"{app.config.root_doc}.html"
            (Path(app.outdir) / "index.html").write_text(
                "<!doctype html>\n"
                '<meta charset="utf-8">\n'
                "<title>FTC Live Edition</title>\n"
                f'<meta http-equiv="refresh" content="0; url={target}">\n'
                f'<link rel="canonical" href="{target}">\n'
                f'<p><a href="{target}">FTC Live Edition</a></p>\n',
                encoding="utf-8",
            )

        app.connect("build-finished", write_root_redirect)

# Set Cookie Banner to disabled by default
cookiebanner_enabled = False

html_context = dict()

if os.environ.get("FTCLIVE_BUILD") == "true":
    html_context['edition_label'] = "FTC Live Edition"

# Configure for local official-esque builds
if(os.environ.get("DOCS_BUILD") == "true"):
    html_context['display_lower_left'] = True

    html_context['current_version'] = version
    html_context['version'] = version

    html_context['downloads'] = list()
    pdfname = str(urlparse.urlparse(os.environ.get("FTCDOCS_URL", default="")).path) + output_name + ".pdf"
    html_context['downloads'].append(('PDF', str(pdfname)))

    html_context['display_github'] = True
    html_context['github_user'] = 'FIRST-Tech-Challenge'
    html_context['github_repo'] = 'ftcdocs'
    html_context['github_version'] = 'main/docs/source/'
    cookiebanner_enabled = True


if(os.environ.get("RTD_DOCS_BUILD") == "true"):
    cookiebanner_enabled = True
    extensions.append('sphinx_sitemap')
    html_baseurl = os.environ.get("FTCDOCS_URL", default="")
    html_context['display_github'] = True
    html_context['github_user'] = 'FIRST-Tech-Challenge'
    html_context['github_repo'] = 'ftcdocs'
    html_context['github_version'] = 'main/docs/source/'

    analytics = {
    'gtag': 'G-7B5F7THY9C'
    }



# Configure RTD Theme
html_theme_options = {
    'navigation_depth': 5,
}

# Avoid duplicate labels
autosectionlabel_maxdepth = 2

# Add support for translations
gettext_compact = False
locale_dirs = ["locale/"]

rediraffe_redirects = "redirects.txt"
rediraffe_branch = "origin/main"
