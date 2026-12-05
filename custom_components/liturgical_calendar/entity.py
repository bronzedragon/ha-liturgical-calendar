from homeassistant.helpers.entity import Entity, DeviceInfo
from homeassistant.helpers.event import async_track_time_change
from homeassistant.util import dt as dt_util
from .engine import snapshot
class LiturgicalEntity(Entity):
    _attr_has_entity_name=True
    _attr_should_poll=False
    def __init__(self,entry,key):
        self._attr_unique_id=f'{entry.entry_id}_{key}'
        self._attr_device_info=DeviceInfo(identifiers={('liturgical_calendar',entry.entry_id)},name='Liturgical Calendar',manufacturer='Liturgical Calendar',sw_version='0.1.1')
        self.key=key
    @property
    def data(self): return snapshot(dt_util.now().date())
    async def async_added_to_hass(self):
        await super().async_added_to_hass()
        self.async_on_remove(async_track_time_change(self.hass,self._refresh,hour=0,minute=0,second=0))
    async def _refresh(self,now):
        self.async_write_ha_state()
