from datetime import timedelta
from homeassistant.components.calendar import CalendarEntity,CalendarEvent
from homeassistant.util import dt as dt_util
from .entity import LiturgicalEntity
from .engine import events
async def async_setup_entry(hass,entry,async_add_entities):
    async_add_entities([LiturgicalCalendar(entry,'calendar')])
class LiturgicalCalendar(LiturgicalEntity,CalendarEntity):
    _attr_name=None
    @staticmethod
    def convert(e):
        return CalendarEvent(start=e.day,end=e.day+timedelta(days=1),summary=e.name,description=f'{e.key}; liturgical color: {e.color}')
    @property
    def event(self):
        d=dt_util.now().date()
        return next((self.convert(e) for y in (d.year,d.year+1) for e in events(y) if e.day>=d),None)
    async def async_get_events(self,hass,start_date,end_date):
        start=dt_util.as_local(start_date); end=dt_util.as_local(end_date)
        return [self.convert(e) for y in range(start.year,end.year+1) for e in events(y) if e.day>=start.date() and (e.day<end.date() or (e.day==end.date() and end.time()!=end.time().replace(hour=0,minute=0,second=0,microsecond=0)))]
    async def _refresh(self,now):
        await super()._refresh(now)
        self.async_update_event_listeners()
