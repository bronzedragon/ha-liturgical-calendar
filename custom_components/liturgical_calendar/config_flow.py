from homeassistant import config_entries
class LiturgicalCalendarConfigFlow(config_entries.ConfigFlow,domain='liturgical_calendar'):
    VERSION=1
    async def async_step_user(self,user_input=None):
        await self.async_set_unique_id('liturgical_calendar')
        self._abort_if_unique_id_configured()
        return self.async_create_entry(title='Liturgical Calendar',data={})
