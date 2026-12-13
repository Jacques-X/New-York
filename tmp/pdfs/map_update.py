from pathlib import Path
import xml.etree.ElementTree as E
import re,copy
ns='http://www.opengis.net/kml/2.2'; E.register_namespace('',ns)
def q(t):return '{'+ns+'}'+t
root=E.parse('tmp/pdfs/ny_itinerary_map_before.kml');doc=root.getroot().find(q('Document'));folders=doc.findall(q('Folder'))
points=[p for f in folders for p in f.findall(q('Placemark')) if p.find(q('Point')) is not None]
def original(term):
 return next(p for p in points if term in p.findtext(q('name')))
def row(term,time,label=None):return (term,time,label)
plans={
2:[row('Sheraton','07:30'),row("St. Peter",'08:00'),row('Lunch near Rockefeller','09:00','Breakfast downtown (venue TBC)'),row('Top of the Rock','11:00'),row('Lunch near Rockefeller','12:30'),row('Fifth Avenue shops','13:45',"Fifth Avenue / St. Patrick's / holiday windows"),row('Lunch near Rockefeller','15:30','Indoor break near Rockefeller Center'),row('Lunch near Rockefeller','16:30','Early dinner near Radio City'),row('Radio City','18:00 arrival / 19:00 show'),row('Sheraton','After show')],
3:[row('Sheraton','08:00'),row('Battery Park','09:00','Battery Park security entry: Liberty & Ellis Island visit'),row('Wall Street','Around 16:00','Wall Street (optional)'),row('Dinner in Tribeca','18:30'),row('Sheraton','After dinner')],
5:[row('Sheraton','09:00'),row('Natural History','10:00–13:15'),row('Natural History','13:15','Lunch near the museum (venue TBC)'),row('Wollman','15:00 check-in / 15:30 skating'),row('Sheraton','After skating')],
6:[row('Sheraton','08:45'),row('Grand Central','09:30'),row('Empire State','11:00'),row('Empire State','12:30','Lunch near Empire State (venue TBC)'),row('Sheraton','14:30','Sheraton Tribeca: rest before cruise')],
7:[row('Sheraton','Before Mass'),row("St. Peter",'Morning TBC'),row('Late Family Brunch','Around 10:30'),row('09:30 Soho','11:30–12:30','Soho browsing (holiday hours permitting)'),row('Broadway Matinee','14:00 TBC'),row("Dinner in Hell",'18:30'),row('Sheraton','After dinner')],
8:[row('Sheraton','08:45'),row('Metropolitan Museum','10:00–12:30'),row('Lunch at the Met','12:30'),row('Central Park Zoo','14:00–15:30'),row('Central Park Zoo','15:30','Cafe break near southeast Central Park (venue TBC)'),row('Upper East Side Shops','16:15','Optional southern Upper East Side browsing'),row('Sheraton','After browsing')],
9:[row('Sheraton','07:30'),row("St. Peter",'08:00'),row('The High Line','10:00'),row('Chelsea Market','11:15–12:30'),row('Second Broadway','14:00 TBC'),row('Times Square','After show'),row("Dinner in Hell",'Around 18:00','Theatre district dinner (venue TBC)'),row('Sheraton','After dinner')],
10:[row('Sheraton','08:00','Sheraton Tribeca: check out / store bags'),row('9/11 Memorial','09:00–12:00','9/11 Museum'),row('9/11 Memorial','12:00','9/11 Memorial'),row('Oculus','12:15','Oculus'),row('Final Relaxed Lunch','12:45','Lunch near WTC / Tribeca (venue TBC)'),row('Sheraton','14:30–15:15','Sheraton Tribeca: collect bags'),row('JFK Airport','Around 17:00 arrival / 20:05 flight','JFK Terminal 8')]
}
# Use location-specific coordinates for previously combined or approximate pins.
coords={'Wall Street (optional)':'-74.0103,40.7075,0','Oculus':'-74.0114,40.7116,0','Optional southern Upper East Side browsing':'-73.9700,40.7650,0','Breakfast downtown (venue TBC)':'-74.0099,40.7127,0'}
for day,rows in plans.items():
 f=folders[day-1]
 for p in f.findall(q('Placemark')):f.remove(p)
 if day==10:f.find(q('name')).text='Day 10–11 — 9/11 Museum, Departure & Inbound Flights'
 if day==8:f.find(q('name')).text='Day 8 — Met Highlights, Central Park & Zoo'
 if day==9:f.find(q('name')).text='Day 9 — High Line, Chelsea, Broadway & Times Square'
 route=[]
 for i,(term,time,label) in enumerate(rows,1):
  src=original(term);label=label or re.sub(r'^\d+\.\s+\S+\s+','',src.findtext(q('name')))
  p=E.SubElement(f,q('Placemark'));E.SubElement(p,q('name')).text=f'{i}. {time} {label}'
  E.SubElement(p,q('description')).text=f'Stop {i}. Planning time only; see revised PDF for details. Venue pins without a booked address are approximate. Theatre pins are provisional until a show is chosen.'
  kind=src.findtext(q('styleUrl')).split('-')[1];style=f'pin-{kind}-{i}'
  if not any(x.get('id')==style for x in doc.findall(q('Style'))):
   template=next(x for x in doc.findall(q('Style')) if x.get('id','').startswith('pin-'+kind+'-'));new=copy.deepcopy(template);new.set('id',style);new.find('.//'+q('href')).text=f'http://maps.google.com/mapfiles/kml/paddle/{i}.png';doc.insert(2,new)
  E.SubElement(p,q('styleUrl')).text='#'+style
  c=coords.get(label,src.find(q('Point')).findtext(q('coordinates')));E.SubElement(E.SubElement(p,q('Point')),q('coordinates')).text=c;route.append(c)
 if day==6:
  p=E.SubElement(f,q('Placemark'));E.SubElement(p,q('name')).text='Evening: NYE cruise — pier and times TBC';E.SubElement(p,q('description')).text='No location pin until cruise operator and pier are confirmed. Return to hotel after disembarkation.'
 p=E.SubElement(f,q('Placemark'));E.SubElement(p,q('name')).text=f'Day {day} — schematic stop order (not navigation)';E.SubElement(p,q('styleUrl')).text='#line-route';E.SubElement(E.SubElement(p,q('LineString')),q('coordinates')).text=' '.join(route)
# Keep retained Brooklyn route, but correct the hotel return label.
for p in folders[3].findall(q('Placemark')):
 n=p.find(q('name'))
 if n is not None and '20:45 Sheraton' in n.text:n.text=n.text.replace('20:45','Around 21:00–21:15')
 if n is not None and 'Free time — DUMBO' in n.text:
  n.text='5. 14:30 Warm indoor break & early dinner in DUMBO'
  p.find(q('description')).text='Indoor rest and early dinner before Dyker Heights; venue to be chosen.'
doc.find(q('description')).text='26 Dec 2026 - 5 Jan 2027. Revised day assignments match the itinerary PDF. Pins show stop order; lines are schematic, not walking or transit routes. Times are planning windows. Restaurants and theatres are approximate unless booked. NYE pier is deliberately unlocated pending cruise selection.'
E.indent(root,space='  ');root.write('ny_itinerary_map.kml',encoding='UTF-8',xml_declaration=True)
