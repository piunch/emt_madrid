"""Constants for EMT Madrid integration."""

from homeassistant.const import CONF_EMAIL, CONF_PASSWORD

DOMAIN = "emt_madrid"

CONF_STOP_ID = "stop_id"
CONF_STATION_ID = "station_id"
CONF_LINES = "lines"
CONF_SENSOR_TYPE = "sensor_type"

SENSOR_TYPE_BUS = "bus"
SENSOR_TYPE_BICIMAD = "bicimad"

DEFAULT_BUS_ICON = "mdi:bus"
DEFAULT_BUS_POSITION_ICON = "mdi:bus-marker"
DEFAULT_BICIMAD_ICON = "mdi:bike"

ATTR_NEXT_BUS = "next_bus"
ATTR_STOP_ID = "stop_id"
ATTR_STOP_NAME = "stop_name"
ATTR_STOP_ADDRESS = "stop_address"
ATTR_LINE = "line"
ATTR_DESTINATION = "destination"
ATTR_ORIGIN = "origin"
ATTR_START_TIME = "start_time"
ATTR_END_TIME = "end_time"
ATTR_MAX_FREQ = "max_frequency"
ATTR_MIN_FREQ = "min_frequency"
ATTR_DISTANCE = "distance"

ATTR_STATION_ID = "station_id"
ATTR_STATION_NUMBER = "station_number"
ATTR_STATION_NAME = "station_name"
ATTR_LATITUDE = "latitude"
ATTR_LONGITUDE = "longitude"
ATTR_STATION_ADDRESS = "station_address"
ATTR_FREE_BASES = "free_bases"
ATTR_BIKES = "bikes"

ATTRIBUTION = "Data provided by EMT Madrid MobilityLabs"
