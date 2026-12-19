# ROADMAP

## Confirmed pre 2.1.0 features OR 2.1.0 features

branding is done (9th dec)

## Confirmed upcoming 2.1.0 features:

Nominatim

    Geocoding, route geocoding, reverse geocoding and more.

routingpy

    Cartons will no longer use routingpy. We will use another, more reliable way to make HTTP requests to OSRM.

    We will probably use urllib. urllib will also be used for the Nominatim integration.

OSRM

    We will expand OSRM functionality with at least:

    A trip() function that returns a route but optimizes the waypoint order.

    A table() function that returns distance and duration matrices.

## Probable 2.1.0 features

    Website for documentation

    GeoJSON export

    New Shapely functionality
