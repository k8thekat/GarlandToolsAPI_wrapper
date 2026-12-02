# Version - 1.5.4 - [9165137](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/9165137)
## License metadata
- *Claude AI-Assisted*
- Bumped the version to `1.5.4`.

### pyproject.toml
- Updated `license` to the SPDX string `GPL-3.0-or-later AND MIT`.
	- setuptools drops the table form on 2027-02-18.
	- The MIT part covers the code borrowed from the upstream fork.
- Added `license-files` with both license files.
- Removed the license classifier.
- Raised the `setuptools` minimum to `77.0`.

### LICENSE
- Replaced the upstream MIT text with the GPLv3 text.

### LICENSE-garlandtools
- Added the upstream MIT license, moved from `LICENSE`.

## neko_devkit 0.4.0
- *Claude AI-Assisted*

### pyproject.toml
- Moved the neko_devkit pin to v0.4.0.

### uv.lock
- Updated neko_devkit to v0.4.0.

### .github/workflows/changelog.yml
- Moved the neko_devkit pin to v0.4.0.

# Version - 1.5.3 - [36d75fe](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/36d75fe)
## neko_devkit 0.3.1
- *Claude AI-Assisted*

### pyproject.toml
- Moved the neko_devkit pin to v0.3.1.

### uv.lock
- Updated neko_devkit to v0.3.1.

### .github/workflows/changelog.yml
- Moved the neko_devkit pin to v0.3.1.

### local.py
- Removed the pyright ignore on `write_data_to_file`.
	- It takes a TypedDict since neko_devkit 0.2.0.

## Dev tooling moved to neko_devkit and version bump to 1.5.3


### .github/scripts/gen_changelog.py
- Removed the script, because `neko-changelog` from neko_devkit generates the changelog.

### .github/workflows/changelog.yml
- Updated to the neko_devkit changelog workflow.
	- Added a uv install step, and a `neko-changelog` run pinned to neko_devkit `v0.1.0` that reads the `NEKO_DEVKIT_TOKEN` secret.
	- Added a commit and push step that runs only when `CHANGELOG.md` changed.
	- Added a `changelog` concurrency group that keeps it to one run at a time.
- Removed the unused `id-token: write` permission.

### .gitignore
- Updated the project folders to take a `.` prefix.
	- `*logs` and `*local_data/` became `.logs/` and `.local_data/`.

### .vscode/settings.json
- Added `python.analysis.supportRestructuredText`.

### .vscode/tasks.json
- Updated the docstring attribute tasks to run `neko-docstring-attrs` from the venv instead of `numpy_template/docstring_attrs.py`.

### NOTES.md
- Fixed the `$` rule in the commit message example, where only a line that starts with `$` is omitted.

### async_garlandtools/__init__.py
- Updated the version from 1.5.2 to 1.5.3.

### local.py
- Removed the `Local`, `SQLHandler`, `LogHandler` and `Launcher` classes and the `DumpParameters`/`WriteDataParameters` TypedDicts.
	- Added imports of `Launcher`, `build_parser`, `run_launcher` and `write_data_to_file` from neko_devkit in their place.
- Updated `LOCAL_DATA_PATH` and `RESPONSE_PATH` to resolve from the working directory.
- Moved local data to `.local_data`.

### numpy_template/docstring_attrs.py
- Removed the script, because `neko-docstring-attrs` from neko_devkit replaces it.

### numpy_template/numpy.mustache
- Fixed the parameter lines to read `name : type`, with the space before the colon that numpydoc uses.

### pyproject.toml
- Removed the `asqlite` dev dependency.
- Added the `neko-devkit` dev dependency, sourced from git at `v0.1.0`.
- Added ruff per-file ignores for `local.py` (`CPY001`, `D103`).
- Updated the pyright exclude from `logs/**` to `.logs/**`.

### uv.lock
- Added `neko-devkit` 0.1.0 and removed `asqlite`.

## Changelog generator fixes


### .github/scripts/gen_changelog.py *w/Claude
- Version lookup also accepts the older `## Version -` header.
- Fixed the first line of every commit being dropped; `git log` was passed `'--format="%B"'`, and without a shell the quotes are literal.
	- Theme headers were lost and a `$` first line was never skipped once a release spanned more than one commit.
- Headers are one `#` deeper than the commit line and always spaced, so `# file.py` becomes `## file.py` and `## Sub` nests as `### Sub`.
- Branch check uses `git branch --show-current` instead of the first line of `git branch`, which is alphabetical.
- The branch error message reported the closed `changelog` file instead of the branch.

# Version - 1.5.2 - [a4a2168](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/a4a2168)
### Overall
Dev tooling, local.py refactor and linting config updates

### .github/scripts/gen_changelog.py
- Searches for first `# Version -` line instead of assuming line 0
	- Handles missing version header gracefully (treats as initial commit)

### .gitignore
- Added `*local_data/` pattern

### .vscode/launch.json
- Added variables reference URL comment

### .vscode/tasks.json (NEW)
- VSCode tasks for docstring attribute generation via numpy_template

### NOTES.md
- Rewrote with version bump instructions and updated commit message structure

### TODO.md
- Added icon try/except TODO and marked template update complete

### async_garlandtools/__init__.py
- Version bump 1.5.1 -> 1.5.2

### async_garlandtools/modules.py
- Added TODO comment for icon endpoint higher-res fallback

### async_garlandtools/_extension.py (NEW)
- Scaffolding for extension classes (Snowflake, Object, Item)

### local.py
- Refactored into a `Local` class with typed methods
- Added `SQLHandler` class wrapping asqlite pool operations
- Added `DumpParameters` and `WriteDataParameters` TypedDicts
- Updated `LogHandler` with sentry placeholder and webhook stub
- Fixed `subprocess.run` to use list args instead of string
- Fixed argparse namespace handling

### numpy_template/docstring_attrs.py (NEW)
- Script to scan Python classes and insert NumPy-style Attributes sections
- Supports preview diff, in-place write, class/line targeting

### pyproject.toml
- Added ruff ignore rules (RUF003, SLF001, TD002, TRY400, T201, ASYNC240, C901, FBT001, FBT002)
- Expanded pyright exclude paths
- Added `asqlite` dev dependency group

### uv.lock
- Updated lockfile for asqlite and corrected package name
Co-Authored-By: Claude Opus 4.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01AfyaxmmRUiEj4vHs2Gn7fa

# Version - 1.5.1 - [84395c2](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/84395c2)
### Minor type change to returned Request errors.
- Changed from `GarlandToolsTypeError` to `GarlandToolsRequestError` to better facilitate the reason behind the error also containing more useful information for debugging.
	- Updated all docs related to the change.

# Version - 1.5.0 - [e509d0e](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/e509d0e)
### Overall
Merge remote-tracking branch 'refs/remotes/origin/development' into development
- Added `Raises` field to function docstrings for any Errors to help usage.
- Added a `try, except` for when attempting to call `.json()` on our data response.

# Version - 1.4.2 - [adf97a4](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/adf97a4)
### Minor update for Icon Type
- Added a `item_custom` field to handle a special item ID case called `fccredit`.

# Version - 1.4.1 - [9ff411c](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/9ff411c)
### Overall
Merge branch 'development' of https://github.com/k8thekat/GarlandToolsAPI_wrapper into development
- There is an item that is not obtained via an id, instead it uses the a string name. eg. `fccredit`.

# Version - 1.4.0 - [ca1f464](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/ca1f464)
### Additional args, kwargs to update `icon` endpoint.
- Added a positional parameter to `icon` called `thumbnail` to force return lower resolution Icon data by default. As higher resolution Icon data can fail to resolve.
- Added additional parameters to `icon` related to `aiohttp.ClientResponse` and a `content_only` flag to force return raw bytes over JSON.

# Version - 1.3.0 - [f7f7021](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/f7f7021)
### Updated data returns
- Added missing key values for `NPC`
- Added missing "partials" key to `NPCResponse`.
- Added two new data types, `Shop` and `Equipment`.
- Doubled `CachedSession` expire_after parameter value. (86400 -> 172800).

# Version - 1.2.2 - [afa3ad7](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/afa3ad7)
### Update for Release.
- Version bump and updated `__version__`.

# Version - 1.2.1-dev - [348efe4](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/348efe4)
### Updated pyproject.toml
- Added a description.
- Fixed ruff lint exclusions and keys.

# Version - 1.2.0-dev - [8bc2796](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/8bc2796)
### Updated Error handling
- Added more information when an error is encountered.
- Relocated the `sample` code to a seperate file.

# Version - 1.1.0-dev - [029b3b9](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/029b3b9)
### Fixed type's for session objects to include `CachedSession`.
- Fixed logic bug in the `node` function.
- Changed `Item.patch` type from `int` to `float`.

# Version - 1.0.0-dev - [3cedb59](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/3cedb59)
### Overall
Merge remote-tracking branch 'refs/remotes/origin/development' into development
- Logic for data structure checking was incorrect, causing a key error.
- Updated `GarlandToolsKeyError` message to be more clear.
- Updated `ItemResponse` key types.

# Version - 0.2.1-dev - [4125129](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/4125129)
### Minor type update for Searches.
- Updated `type` key for `SearchResponse` from `Any` to `str`.
	- Added a brief doc showcasing some of its possible values.

# Version - 0.2.0-dev - [248205f](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/248205f)
### Bug fix for language var.
- Key error with `item()` endpoint fixed.
- Failure to setup language parameter during init fixed.
- Sorted classes in `_types` file.

# Version - 0.1.3-dev - [e8a9bf5](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/e8a9bf5)
### Minor Type changing.
- Updated typecheckingMode for pyright to `strict`.
- Fixed typing for `InstanceData` and `LeveResponse`.
- Removed un-needed logic in `GarlandToolsAsync.close()` function.
- Removed an unused import from `_enums.py`.

# Version - 0.1.2-dev - [016e13a](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/016e13a)
### Minor changes to Changelog structure.
- Fixed older changelog structure.

# Version - 0.1.1-dev - [e260452](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/e260452)
### Fixed typo in gitHub actions.
- Removed extra "release_level" literals from lib.
- Added development files.

# Version - 0.0.2 - [ac6e652](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/ac6e652)
### Organization and cleanup.
- Updated dependencies based upon feedback.
	- Updated `uv`.
- Added an `ISSUES` template.
- Added VScode `extensions.json`.
- Removed `Patch` Enum as it wasn't used.
- Updated docstrings and commenting for types.
	- Sorted types in alphabetical order.
- Misc documentation updates.

# Version - 0.0.1 - [7503bd5](https://github.com/k8thekat/GarlandToolsAPI_wrapper/commit/7503bd5)
### First commit.

# Version - 0.0.0 - [000000] 
### Init...
- Init of the changelog/Repo.