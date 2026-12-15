# dash-openwebicons

dash-openwebicons is a cheat sheet for [Dash](https://kapeli.com/dash) with all [OpenWeb Icons](https://pfefferle.dev/openwebicons/) and their CSS classes.

The keyword for the search is `owi`.

![](screenshot.png)

## Installing

Open the preferences of Dash, switch to `Downloads`, click `+` and enter the feed URL
`https://raw.githubusercontent.com/pfefferle/dash-openwebicons/master/openwebicons.xml`.

## Build

The build needs git and Python 3 with the packages from `requirements.txt` (`$ pip install -r requirements.txt`).

`$ ./build.py` downloads the icons to `cache`, generates `openwebicons.docset` and packs `openwebicons.tgz`. With `--cached` it uses the icons of the last download.

The build uses the latest version of the [font](https://github.com/pfefferle/openwebicons), new icons are added automatically.

## Release

The "Release docset" workflow checks for a new version of the [OpenWeb Icons](https://github.com/pfefferle/openwebicons/releases) every week. If there is one, it builds the docset, creates the GitHub release with the same version and updates `openwebicons.xml`, so that Dash offers the update.

To release a version by hand, run the workflow on the `master` branch. Without a version it uses the latest one. The docset always has the content of the latest version. On any other branch, the workflow only builds the docset and attaches it to the run.

## Licenses

The icons and the font are published under the [SIL Open Font License 1.1](https://github.com/pfefferle/openwebicons/blob/main/LICENSE-OFL.txt).
