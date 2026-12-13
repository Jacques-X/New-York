from pathlib import Path
import xml.etree.ElementTree as E,re,copy
ns='http://www.opengis.net/kml/2.2';E.register_namespace('',ns)
def q(t):return '{'+ns+'}'+t
root=E.parse('ny_itinerary_map.kml');doc=root.getroot().find(q('Document'));fs=doc.findall(q('Folder'))
s=Path('ny_itinerary.tex').read_text();days=re.split(r'\\dayheading\{',s)[1:]
def plain(x):
 for a,b in [(r'\textquotesingle ',"'"),(r'\&','&'),(r'\$','$'),(r'$\sim$','~'),(r'$\rightarrow$','to'),('--','–')]:x=x.replace(a,b)
 return x.replace('{','').replace('}','')
def args(line):
 out=[];depth=0;start=None
 for i,c in enumerate(line):
  if c=='{' and (i==0 or line[i-1]!='\\'):
   if depth==0:start=i+1
   depth+=1
  elif c=='}' and (i==0 or line[i-1]!='\\'):
   depth-=1
   if depth==0:out.append(line[start:i])
 return out
for i,(f,day) in enumerate(zip(fs,days)):
 rows=[]
 for line in day.splitlines():
  if line.startswith(r'\travel'):
   a=args(line);assert len(a)==4,(line,a)
   cost=re.match(r'\\travel\[(.*?)\]',line)
   rows.append(' | '.join(plain(x) for x in a)+((' | '+plain(cost.group(1))) if cost else ''))
 d=f.find(q('description'));d.text=(d.text or '').split('\nTRANSPORT')[0]+'\nTRANSPORT — revised for five travellers; times are planning estimates:\n'+'\n\n'.join(rows)
 # Update timing labels that changed.
 for pm in f.findall(q('Placemark')):
  n=pm.find(q('name'))
  if n is None:continue
  if i==0 and 'Sheraton' in n.text:n.text='2. Around 21:00–22:30 Sheraton Tribeca';pm.find(q('description')).text='AirTrain to Howard Beach, then Manhattan-bound A to Canal St; walk 2–4 min. $41.75 group total. Arrival varies with immigration and baggage. Canal St requires stairs.'
  if i==3 and 'Brooklyn Bridge' in n.text and pm.find(q('Point')) is not None:n.text='2. 09:25–10:10 Brooklyn Bridge crossing'
  if i==3 and 'Warm indoor' in n.text:n.text='5. 14:30–16:15 Warm indoor break & early dinner in DUMBO'
  if i==3 and 'Sheraton' in n.text and '21:' in n.text:n.text='7. Around 20:45–21:05 Sheraton Tribeca';pm.find(q('description')).text='Return from Dyker Heights via 79 St D to W 4 St, change to downtown A/C/E to Canal St.'
  if i==9 and 'collect bags' in n.text:n.text='6. 14:30–15:00 Sheraton Tribeca: collect bags'
  if i==9 and 'JFK Terminal' in n.text:pm.find(q('description')).text='Leave hotel at 15:15: Far Rockaway-bound A from Canal St to Howard Beach, then AirTrain to T8. Target 16:45–17:00 arrival. $41.75 group fare before caps; check service first.'
# An explicit transfer folder keeps the main attraction numbering intact.
f=E.SubElement(doc,q('Folder'));E.SubElement(f,q('name')).text='Transport — stations and airport interchanges';E.SubElement(f,q('description')).text='Transfer points, not extra sightseeing stops. Use the day-folder transport notes and PDF for direction, fare and timing. Coordinates are map aids; follow station signs for the actual entrance.'
locations=[('Canal St A/C/E — beside hotel','-74.0053,40.7209,0','Main hotel station at Sixth Ave/West Broadway. Stairs, no street-to-platform elevator. Airport A, Midtown E, museum C.'),('Canal St 1 — Varick St','-74.0069,40.7229,0','Separate station; downtown 1 to South Ferry for Battery Park.'),('Canal St 6 / N/Q/R/W — Lafayette/Broadway','-74.0015,40.7189,0','Eastern complex, 10–12 min walk from hotel. 6 to Grand Central; N/R return from southeast Central Park.'),('Howard Beach — A / AirTrain','-73.8303,40.6605,0','Recommended JFK interchange. AirTrain five-person fare $26.75 on ONE method; city subway five fares $15 on individual methods. Outbound A must say Far Rockaway.'),('Jamaica — AirTrain / LIRR / E','-73.8080,40.6997,0','Backup via E to Canal; or faster rail section on LIRR to Penn with another subway transfer. Check live connections.'),('Penn Station — LIRR / A/C/E','-73.9937,40.7506,0','A/C/E subway on Eighth Avenue side. Use downtown trains to Canal after LIRR.'),('5 Av/53 St — E','-73.9752,40.7602,0','E for Rockefeller Center / Radio City; downtown return train says World Trade Center.'),('Court St — R','-73.9918,40.6941,0','DUMBO to Dyker Heights: Bay Ridge-bound R to 86 St.'),('86 St / Fourth Ave — R','-74.0284,40.6227,0','Walk 25–30 min east/north to Dyker Heights central lights.'),('79 St / New Utrecht Ave — D','-73.9950,40.6136,0','After lights, walk about 20–25 min; Manhattan/Bronx-bound D to W 4 St, then downtown A/C/E to Canal.'),('W 4 St — A/C/E and D interchange','-74.0005,40.7323,0','Free in-station change D to downtown A/C/E; also near St. Joseph church.'),('81 St — C / M79-SBS','-73.9720,40.7814,0','C for Natural History; eastbound M79 across park for the Met. Check active bus stop in MTA app.'),('59 St–Columbus Circle — A/C','-73.9819,40.7683,0','Return from Wollman: downtown A/C to Canal.'),('5 Av/59 St — N/R','-73.9733,40.7648,0','Return from southeast Central Park: downtown N/R to Canal/Broadway, then walk west to hotel.')]
for name,c,d in locations:
 pm=E.SubElement(f,q('Placemark'));E.SubElement(pm,q('name')).text=name;E.SubElement(pm,q('description')).text=d;E.SubElement(pm,q('styleUrl')).text='#pin-hotel-1';E.SubElement(E.SubElement(pm,q('Point')),q('coordinates')).text=c
# Airport route lines include the recommended interchange (schematic only).
for idx in [0,9]:
 f=fs[idx]
 for pm in f.findall(q('Placemark')):
  co=pm.find(q('LineString')+'/'+q('coordinates'))
  if co is not None:
   if idx==0:co.text='-73.7900,40.6460,0 -73.8303,40.6605,0 -74.0053,40.7209,0 -74.0044,40.7233,0'
   else:
    a=co.text.split();a[-1:]=['-74.0053,40.7209,0','-73.8303,40.6605,0','-73.7900,40.6460,0'];co.text=' '.join(a)
   pm.find(q('name')).text=f'Day {idx+1} — schematic order via Howard Beach (not track geometry)'
E.indent(root,space='  ');root.write('ny_itinerary_map.kml',encoding='UTF-8',xml_declaration=True)
