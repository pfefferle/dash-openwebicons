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

New icons are added automatically.

## Release

Run the "Release docset" workflow on the `master` branch and enter the new version. It builds the docset from the latest icons, creates the GitHub release and updates `openwebicons.xml`, so that Dash offers the update. On any other branch, the workflow only builds the docset and attaches it to the run.

## Licenses

The icons and the font are published under the [SIL Open Font License 1.1](https://github.com/pfefferle/openwebicons/blob/main/LICENSE-OFL.txt).
