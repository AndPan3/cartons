# cartons

<p align="center">
  <img src="https://raw.githubusercontent.com/AndPan3/cartons/main/otherfiles/brand/logo-full.png" width="50%" alt="cartons logo">
</p>

## Welcome

How far can you drive from Bern in 15 minutes? Which roads would you take to Zürich? How would you share that route as an interactive map?

cartons is an open-source Python library from Switzerland for working with routes, places and geometry. You can start with a place name, a pair of coordinates or a path you already have.

> [!NOTE]
> These pages cover **cartons 3.1.0 in development**. For the examples below, [install the development version](installation.md#install-from-github). If you use [2.0.3.post1](https://pypi.org/project/cartons/2.0.3.post1/), see the [migration guide](migration.md).

## Where to find what

Start with the [quickstart](quickstart.md) to draw your first map. The [documentation guide](main.md) lists every page and all 31 public functions.
If you don't understand something, just check our [Reddit community](https://www.reddit.com/r/cartonspython/) out!

## Capabilities

| I want to… | Start with |
|---|---|
| Draw a line through my own coordinates | [Draw your first map](quickstart.md#draw-your-first-map) |
| Look up a place by name | [Geocode Bern](examples.md#geocode) |
| Find the driving distance and travel time | [Read an OSRM route](examples.md#route) |
| Follow the road between two points | [Map a route](examples.md#map_route) |
| Find the nearest routable road | [Snap coordinates](examples.md#snap) |
| Show labelled points | [Map markers](examples.md#markers) |
| Combine several maps | [Merge maps](examples.md#merge) |
| See the area reachable in a given time | [Map isochrones](examples.md#map_isochrones) |
| Find the centre of a line or check for crossings | [Geometry examples](examples.md#geometry) |
| Choose a geometry format | [Formats and exports](main.md#formats-and-exports) |
| Check an HTTP response | [Send a request](examples.md#request) |

## Why cartons

Say you want a map of a drive from Bern to Zürich. Give `quick_map()` your waypoints and a routing server. cartons requests the route, extracts the road geometry, puts the coordinates in the order Folium expects and fits the map to the whole trip.

You get a regular Folium map. Add your own layers, change the markers or save it as HTML. If you only need the road geometry, `linestring_route()` gives you a Shapely line to work with directly.

Made in Switzerland. The mallard is intentional. 🦆
