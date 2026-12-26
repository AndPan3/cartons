# FAQ

[Documentation](main.md) · [Examples](examples.md)

## Why a duck?

Why not?

The official mascot of cartons is a mallard (*Anas platyrhynchos*). 🦆

## Help

Hmmmmm you could check out [Reddit community](https://www.reddit.com/r/cartonspython/) out.

## What order do the coordinates go in?

**Longitude, latitude.** For Bern, use `(7.4442, 46.9469)`. cartons handles the conversion to Folium's order. See [Coordinates](coordinates.md) if you're adding your own markers.

## Why use cartons instead of OSMnx or a mix of Shapely, Folium and an HTTP client?

Use cartons when you have a task like “show me a route between these two addresses”. With `map_geocode_route()`, you give cartons the names and the services to use. It looks up each stop, requests a route and draws the result on a Folium map.

If you're building or analysing a street graph from OpenStreetMap data, [OSMnx](https://osmnx.readthedocs.io/) is a good fit. If you need full control over HTTP requests, geometry operations or map layers, you can work directly with Requests, Shapely and Folium. You can mix those approaches too. For example, add your own Folium layers to a map returned by cartons.

## Do I need to run my own server?

You need access to the appropriate service for routing, snapping, geocoding and travel-time areas. You can use a hosted service or run one yourself. See the [server table](quickstart.md#server-requirements) for each function.

## Why does localhost refuse the connection?

`localhost` points to the machine running your Python code. Installing cartons does not start OSRM or Valhalla. If your routing server runs on another computer, replace `localhost` with its hostname and use the port where the service listens.

## Can I use cartons offline?

Geometry operations, `draw()`, `markers()` and `merge()` work locally. Routing and geocoding can also work without internet access if the services and their datasets are available on your network. For a fully offline map you also need local copies of the tiles, JavaScript and CSS used by the HTML file.

## Why does my route go straight through buildings?

`draw()` joins your coordinates in order. To follow streets, use `quick_map()` or [`map_route()`](examples.md#map_route). If you already have a route, pass its full geometry to `draw()` instead of just the start and end points.

## Why is my geometry length so small?

With longitude and latitude, `length()` measures a line in degrees. `distance()` measures the shortest gap between two lines, which is zero if they touch. For the length of a drive in metres, read the [routing result](examples.md#route).

## Why do I get a KeyError for routes?

Check the engine and options. OSRM uses `trips` for optimised trips. Valhalla normally uses `trip` for a standard route, and switches to an OSRM-style response when you request GeoJSON. A matrix has its own structure. See the [response guide](migration.md#choose-the-right-key).

## Why is a function missing after installation?

Check which copy of cartons Python imported with `python -c "import cartons; print(cartons.__file__)"`. If you're running an older version, [install the development version](installation.md#install-from-github) to use the new functions. If the path points to your own script named `cartons.py`, rename the script so Python can find the package.

## Can I change the map tiles?

Yes. Use a configurable function such as `draw()` or `map_route()` and pass `tiles` and `attribution`. The [map example](examples.md#map_route) shows both. `markers()` and `merge()` accept `tiles` and `attr`. `quick_map()` uses a fixed MIERUNE layer. Check the [provider's credits](https://mierune.github.io/tiles/) before sharing maps.

## Can I put a route and an isochrone on the same map?

Yes. Pass the maps to [`merge()`](api/visualisation.md#merge). It copies the geographical layers into one map, including markers and tooltips, and fits the combined bounds.

## How do I label a route or marker?

Pass `tooltip="My route"` to `map_route()`, `quick_map()` or `draw()`. With `markers()`, supply a list of names matching the coordinate list. Geocoded markers and routes already use the requested place names by default.

## Where can I report a bug?

Open a [GitHub issue](https://github.com/AndPan3/cartons/issues) with your Python and cartons versions, the smallest example that reproduces the issue and the traceback. Include the engine and profile if relevant. Replace private addresses, credentials and internal server names before posting.
