from homeassistant.components.sensor import SensorEntity,SensorDeviceClass
from .entity import LiturgicalEntity
async def async_setup_entry(hass,entry,async_add_entities):
    async_add_entities([LiturgicalSensor(entry,k) for k in ('season','color','observance','lectionary_year','next_observance','next_observance_date')])
class LiturgicalSensor(LiturgicalEntity,SensorEntity):
    def __init__(self,entry,key):
        super().__init__(entry,key)
        self._attr_name=key.replace('_',' ').capitalize()
        if key=='next_observance_date': self._attr_device_class=SensorDeviceClass.DATE
    @property
    def native_value(self): return self.data[self.key]
    @property
    def extra_state_attributes(self):
        return {'observances':self.data['observances']} if self.key=='observance' else None
