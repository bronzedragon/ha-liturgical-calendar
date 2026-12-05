from homeassistant.components.binary_sensor import BinarySensorEntity
from .entity import LiturgicalEntity
async def async_setup_entry(hass,entry,async_add_entities):
    async_add_entities([HolyWeek(entry,'holy_week')])
class HolyWeek(LiturgicalEntity,BinarySensorEntity):
    _attr_name='Holy week'
    @property
    def is_on(self): return self.data[self.key]
