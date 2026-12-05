"""Pure Gregorian liturgical date calculations."""
from datetime import date, timedelta
from dataclasses import dataclass

@dataclass(frozen=True)
class Observance:
    day: date
    key: str
    name: str
    color: str


def easter(y):
    a=y%19; b,c=divmod(y,100); d,e=divmod(b,4)
    f=(b+8)//25; g=(b-f+1)//3
    h=(19*a+b-d-g+15)%30; i,k=divmod(c,4)
    l=(32+2*e+2*i-h-k)%7; m=(a+11*h+22*l)//451
    month,day=divmod(h+l-7*m+114,31)
    return date(y,month,day+1)


def advent(y):
    d=date(y,11,27)
    return d+timedelta(days=(6-d.weekday())%7)


def events(y):
    e=easter(y); a=advent(y); ep=date(y,1,6)
    rows=[]
    def add(d,k,n,c): rows.append(Observance(d,k,n,c))
    for offset,key,name,color in [(-49,'transfiguration','Transfiguration Sunday','white'),(-46,'ash_wednesday','Ash Wednesday','purple'),(-7,'palm_sunday','Palm Sunday','red'),(-3,'maundy_thursday','Maundy Thursday','white'),(-2,'good_friday','Good Friday','black'),(-1,'holy_saturday','Holy Saturday','black'),(0,'easter','Easter Sunday','white'),(39,'ascension','Ascension Day','white'),(49,'pentecost','Pentecost','red'),(56,'trinity','Trinity Sunday','white')]:
        add(e+timedelta(days=offset),key,name,color)
    for month,day,key,name,color in [(1,6,'epiphany','Epiphany','white'),(2,2,'presentation','Presentation of Jesus','white'),(3,25,'annunciation','Annunciation','white'),(10,31,'reformation','Reformation Day','red'),(11,1,'all_saints',"All Saints' Day",'white'),(12,24,'christmas_eve','Christmas Eve','white'),(12,25,'christmas','Christmas Day','white')]:
        add(date(y,month,day),key,name,color)
    add(ep+timedelta(days=7-((ep.weekday()+1)%7)),'baptism','Baptism of the Lord','white')
    add(a-timedelta(days=7),'christ_the_king','Christ the King Sunday','white')
    for i in range(4): add(a+timedelta(days=7*i),f'advent_{i+1}',f'Advent Sunday {i+1}','purple')
    return sorted(rows,key=lambda x:x.day)


def season(d):
    e=easter(d.year); a=advent(d.year)
    if d>=date(d.year,12,25) or d<date(d.year,1,6): return 'christmas','white'
    if d>=a: return 'advent','purple'
    if d<e-timedelta(days=46): return 'epiphany','green'
    if d<e-timedelta(days=3): return 'lent','purple'
    if d<e: return 'triduum','purple'
    if d<=e+timedelta(days=49): return 'easter','white'
    return 'after_pentecost','green'


def snapshot(d):
    s,c=season(d); ev=events(d.year); today=[x for x in ev if x.day==d]
    # Christmas Eve takes priority over Advent Sunday when they coincide.
    today.sort(key=lambda x: (x.key == 'christmas_eve', x.key not in ('presentation','annunciation','reformation','all_saints')),reverse=True)
    upcoming=[x for x in ev+events(d.year+1) if x.day>d]
    nxt=upcoming[0]
    return dict(season=s,color=today[0].color if today else c,observance=today[0].key if today else 'none',observances=[x.name for x in today],lectionary_year='ABC'[(d.year+(d>=advent(d.year))-1)%3],next_observance=nxt.name,next_observance_date=nxt.day,holy_week=easter(d.year)-timedelta(days=7)<=d<easter(d.year))
