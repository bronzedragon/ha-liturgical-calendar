# Liturgical Calendar v0.1.1

![Liturgical Calendar](custom_components/liturgical_calendar/brand/icon.png)

Local brand icons are bundled for Home Assistant 2026.3 and later.
A local, read-only Western Protestant calendar for Home Assistant. Uses Gregorian Easter and the RCL A/B/C cycle (not scripture readings). A single default profile uses purple Advent, fixed feast dates, and a distinct Triduum season. Denominational transfers, optional observance selection and alternate colors are not yet implemented. Dates change at local midnight, not sunset.

## Manual installation
Copy `custom_components/liturgical_calendar` into `/config/custom_components/`, restart Home Assistant, and add Liturgical Calendar under Settings > Devices & services. No external dependencies or API keys. HACS metadata is included, but HACS validation is pending.

Entities: season, color, observance, lectionary year, next observance, next observance date, Holy Week binary sensor, and read-only observance calendar. Entity IDs may vary. The next observance is strictly after today; overlapping observances are retained in the observance sensor attribute and calendar.

## Tests
`python -m unittest discover -s tests -v` runs pure date-engine checks without Home Assistant. Runtime integration testing is required before production use.

## Roadmap
- v0.1.1: Branding icon (implemented).
- v0.1.2: Numbered liturgical Sundays, season start/end dates, multi-day season events, Advent candle count, observance precedence and expanded calendar reference tests.
- v0.3.0: Denominational profiles and transferred observances.
- v0.4.0: Configurable liturgical colors.
- v0.5.0: Automation and Matrix Display compatibility.
- v0.6.0: Distribution and documentation.
- v1.0.0-rc1: Runtime and reference testing.
- v1.0.0: Production release.

## References
- https://www.commontexts.org/rcl/
- https://www.elca.org/worship-with-us/church-year-and-observances
- https://contributors.home-assistant.io/core/entities/calendar/
