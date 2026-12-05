import importlib.util, sys, unittest
from datetime import date,timedelta
from pathlib import Path
spec=importlib.util.spec_from_file_location('engine',Path(__file__).resolve().parents[1]/'custom_components/liturgical_calendar/engine.py')
m=importlib.util.module_from_spec(spec); sys.modules['engine']=m; spec.loader.exec_module(m)
class CalendarTests(unittest.TestCase):
    def test_easter(self):
        for y,month,day in [(2024,3,31),(2025,4,20),(2026,4,5),(2027,3,28),(2028,4,16)]: self.assertEqual(m.easter(y),date(y,month,day))
    def test_advent(self):
        self.assertEqual(m.advent(2026),date(2026,11,29))
        for y in range(1900,2101): self.assertEqual(m.advent(y).weekday(),6)
    def test_cycle(self):
        self.assertEqual(m.snapshot(date(2026,11,28))['lectionary_year'],'A')
        self.assertEqual(m.snapshot(date(2026,11,29))['lectionary_year'],'B')
    def test_seasons(self):
        for d,s in [(date(2026,12,5),'advent'),(date(2027,1,1),'christmas'),(date(2026,2,18),'lent'),(date(2026,4,3),'triduum'),(date(2026,4,5),'easter'),(date(2026,5,25),'after_pentecost')]: self.assertEqual(m.season(d)[0],s)
    def test_pentecost(self): self.assertEqual(m.snapshot(date(2026,5,24))['color'],'red')
    def test_overlap(self): self.assertEqual(m.snapshot(date(2023,12,24))['observance'],'christmas_eve')
    def test_holy_week(self): self.assertTrue(m.snapshot(date(2026,4,3))['holy_week'])
    def test_next_year(self): self.assertEqual(m.snapshot(date(2026,12,31))['next_observance_date'],date(2027,1,6))
