# ROADMAP

## Local NetworkX routing

Introduce offline routing using NetworkX and automatically downloaded OpenStreetMap data, without requiring an external routing server.

### Proposed functions

```python
area = cartons.download(coords)
route = cartons.localroute(area, coords)
```

- `download()` — Calculates a bounding box and downloads the corresponding OSM road network.
- `localroute()` — Calculates routes locally using the downloaded network.
