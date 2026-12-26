# Installation

[Documentation](main.md) · [Quickstart](quickstart.md) · [Reddit community](https://www.reddit.com/r/cartonspython/)

Use **Python 3.10 or newer**. Choose the [development branch](#install-from-github) for the 3.1.0 examples or [PyPI](#install-from-pypi) for the published release.

## Create a virtual environment

From your project directory, run the following command. If your system uses `python3` or `py`, use that command to create the environment.

```bash
python -m venv .venv
```

Activate it in your shell.

| Shell | Command |
|---|---|
| Fish | `source .venv/bin/activate.fish` |
| Bash or Zsh | `source .venv/bin/activate` |
| PowerShell on Windows | `.\.venv\Scripts\Activate.ps1` |

## Install from GitHub

The following options require Git. Choose one.

### Use the development version

```bash
python -m pip install "git+https://github.com/AndPan3/cartons.git@cartons-dev"
```

### Work on the source

```bash
git clone --branch cartons-dev https://github.com/AndPan3/cartons.git
cd cartons
python -m pip install -e .
```

If you've already checked out `cartons-dev`, run just the last command from the directory containing `pyproject.toml`. The editable install picks up your changes to the Python files.

## Install from PyPI

```bash
python -m pip install cartons
```

This installs the published release. To try 3.1.0 before it is published, use the development branch above. For a project that still depends on the old API, pin it with `python -m pip install "cartons==2.0.3.post1"`. See [Migration](migration.md) before updating that project.

## Check your installation

```bash
python -m pip show cartons
python -c "import cartons; print(cartons.__file__)"
```

The first command displays the installed package version. The second shows the file Python imports. For the 3.1.0 development checkout, the version should be 3.1.0. Check the import path as well if you're working on a local copy.

The development version uses Requests, Folium and Shapely. If an older environment has Shapely 1.x, upgrade with `python -m pip install --upgrade "shapely>=2"` to get the geometry functions cartons imports.

## Try your first function

This works on both 2.0.3.post1 and the development branch. Run it in Python from a directory where you can save files.

```python
import cartons

line = cartons.draw([(7.4442, 46.9469), (8.5417, 47.3769)])
line.save("first-map.html")
```

Open `first-map.html` in a browser. No routing server is needed to create the file. The browser may fetch map tiles and other assets when you view it.

For a road route, [choose a server](quickstart.md#servers). To explore the rest of the library, [find a function](main.md#find-a-function).

## Run the tests

From the repository root, install the source using the editable install above. Then run the same scripts as [GitHub Actions](../.github/workflows/tests.yml).

```bash
python otherfiles/Testing/imports.py
python otherfiles/Testing/route.py
python otherfiles/Testing/map_route.py
python otherfiles/Testing/quickmap.py
python otherfiles/Testing/draw.py
python otherfiles/Testing/snap.py
python otherfiles/Testing/markers.py
python otherfiles/Testing/merge.py
python otherfiles/Testing/formats.py
```

The tests use Python's `unittest` module and mock HTTP responses at the transport layer. They check the request URLs and payloads, invalid inputs, returned geometry, map layers, tooltips and HTML rendering without needing live routing or geocoding servers.

To verify results from real services, run the [examples](examples.md) using your own server URLs.
