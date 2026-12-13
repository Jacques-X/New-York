from pathlib import Path
import re,xml.etree.ElementTree as E,copy
p=Path('ny_itinerary.tex');s=p.read_text()
def day(n,t):
 global s
 s,c=re.subn(r'\\dayheading\{'+str(n)+r'\}.*?(?=\\dayheading)',lambda m:t.strip()+'\n\n',s,flags=re.S);assert c==1
day(2,r'''
\dayheading{2}{Sunday 27 December 2026}{Rockefeller Center, Cathedral Mass \& Rockettes}
\evcard[foodorange]{08:45--09:30}{Breakfast near the hotel}{An unhurried start; no early Mass today}{}
\travel{09:30}{Walk to Canal St; uptown R to 49 St; Rockefeller Center}{$\sim$40--50 min}{Allow for station access and waiting}
\evcard[navy]{10:30--12:00}{Rockefeller Center / Top of the Rock}{Proposed ticket window; keep time for lunch and cathedral arrival}{Check dated price}
\evcard[foodorange]{12:00--12:35}{Lunch near Rockefeller Center}{Choose somewhere close to the cathedral}{}
\travel{12:35}{Walk to St. Patrick's Cathedral}{$\sim$5--10 min}{Fifth Avenue between 50th and 51st Streets; aim to be seated by 12:45}
\evcard[massred]{13:00--14:00}{Mass --- St. Patrick's Cathedral}{English Mass with music. Published regular Sunday start: 13:00; reconfirm Christmas-week schedule. This also replaces the separate cathedral sightseeing stop}{}
\evcard[navy]{14:00--15:30}{Fifth Avenue \& holiday windows}{Include a short Bryant Park stop if time allows}{Free / shopping}
\evcard[tealc]{15:30--16:30}{Warm indoor break}{Sit down for coffee; keep the afternoon flexible}{}
\evcard[foodorange]{16:30--17:30}{Early dinner near Radio City}{}{}
\travel{17:30}{Walk to Radio City Music Hall}{$\sim$10--20 min}{Aim to arrive by 18:00 for security and seating}
\evcard[showpurple]{19:00}{Radio City --- \textit{Christmas Spectacular}}{Proposed curtain time; confirm booked performance. Arrive one hour early}{Check dated price}
\travel{After show}{Walk to 49 St; downtown R to Canal St; walk to hotel}{$\sim$40--50 min}{Use 49 St for the R, not Rockefeller Center station; check live service}
''')
day(7,r'''
\dayheading{7}{Friday 1 January 2027}{Soho, St. Francis Mass \& Broadway}
\evcard[foodorange]{09:45--10:30}{Family brunch in Tribeca or Soho}{A later start after the NYE cruise; choose a venue near your browsing route}{}
\evcard[navy]{10:30--11:00}{Short Soho browse / souvenir shopping}{Holiday openings may be later; use this as a short neighbourhood stroll if shops are closed}{}
\travel{11:00}{Walk to Canal St A/C/E; uptown to 34 St--Penn; church}{$\sim$35--45 min}{St. Francis of Assisi, 135 West 31st Street; aim to arrive by 11:45}
\evcard[massred]{12:00 --- PROVISIONAL}{Mass --- St. Francis of Assisi}{New Year's Day 2027 schedule not yet verified. Noon is supported by its regular weekday schedule and January 1, 2026 Mass-intention listing, not a confirmed 2027 service. Reserve until about 13:00; reconfirm with parish before fixing the day}{}
\travel{After Mass, around 13:00}{Walk north to the selected Broadway theatre}{$\sim$20--30 min}{Aim to arrive by 13:30 for a 14:00 curtain; route depends on show. If holiday Mass timing differs, revise this pairing before booking}
\evcard[showpurple]{14:00 --- to confirm}{First Broadway matinee}{Show TBD --- \& Juliet / Stranger Things / Lion King. Confirm holiday schedule before booking}{\$80--\$200+ estimate}
\evcard[tealc]{After show}{Coffee / flexible indoor break}{Length depends on the selected production}{}
\travel{Before dinner}{Walk to Hell's Kitchen}{$\sim$10--20 min}{Restaurant to be chosen}
\evcard[foodorange]{18:30}{Dinner in Hell's Kitchen}{}{}
\travel{After dinner}{Walk to 42 St--Port Authority; downtown A/C to Canal St; hotel}{$\sim$35--45 min}{Check live service}
''')
day(9,r'''
\dayheading{9}{Sunday 3 January 2027}{Chelsea, Broadway \& Greenwich Village Mass}
\evcard[foodorange]{08:45--09:15}{Breakfast near the hotel}{Mass is in the evening today}{}
\travel{09:15}{Walk to Canal St A/C/E; uptown to 14 St; High Line}{$\sim$35--45 min}{Use 14 St--8 Av; the 1 train stops on Seventh Avenue}
\evcard[navy]{10:00--11:00}{The High Line}{Short out-and-back stroll from the Chelsea / Meatpacking end; weather permitting}{Free}
\travel{11:00}{Walk to Chelsea Market}{$\sim$10--15 min}{Exit near 15th/16th St}
\evcard[foodorange]{11:15--12:30}{Chelsea Market browsing \& lunch}{}{}
\travel{12:30}{Walk to 14 St--8 Av; uptown A/C/E to 42 St; theatre}{$\sim$35--45 min}{Aim to arrive around 13:15--13:30}
\evcard[showpurple]{14:00 --- to confirm}{Second Broadway matinee}{Confirm curtain time and running time; allow time to leave Midtown by 17:00}{\$80--\$200+ estimate}
\evcard[navy]{After show, until 17:00}{Times Square}{Short visit for lights and photos. Shorten if the show runs late; protect the evening Mass transfer}{Free}
\travel{By 17:00}{Walk to 42 St--Port Authority; downtown A/C/E to W 4 St; church}{$\sim$35--45 min}{St. Joseph's, 371 Sixth Avenue at Washington Place; aim to arrive by 17:45}
\evcard[massred]{18:00--19:00}{Mass --- St. Joseph's, Greenwich Village}{Published regular Sunday start: 18:00, with contemporary music. Reconfirm holiday-week schedule; one hour is a planning allowance}{}
\evcard[foodorange]{Around 19:15}{Dinner in Greenwich Village}{Moved from the theatre district; choose somewhere near the church}{}
\travel{After dinner}{Walk to Sheraton Tribeca}{$\sim$20--30 min}{Return south toward Canal Street; taxi if preferred}
''')
# Make verification status and source links accessible inside the travel document.
refs=r'''
\newpage
\section*{Reference: Three Churches for Mass}
\textbf{Checked 20 September 2026.} All three are Catholic churches. Sunday times below are published regular schedules, not date-specific Christmas-week confirmations. January 1 remains provisional; recheck parish holiday notices before booking around it.
\begin{refcard}[massred]{27 December --- St. Patrick's Cathedral, 13:00}
Fifth Avenue between 50th and 51st Streets. English Sunday Mass with music; the cathedral advises allowing about one hour for Sunday Mass. Arrive around 12:45.\\
\href{https://www.saintpatrickscathedral.org/faqs}{Official Mass schedule and visitor information}. Telephone: 212-753-2261.
\end{refcard}
\begin{refcard}[massred]{1 January --- St. Francis of Assisi, noon PROVISIONAL}
135 West 31st Street. The regular weekday schedule lists noon, and the parish's Mass-intention document lists noon for January 1, 2026. Neither confirms January 1, 2027. Recheck the specific New Year's Day schedule and adjust the matinee pairing if necessary.\\
\href{https://stfrancisnyc.org/mass-times/}{Official regular Mass schedule}; \href{https://stfrancisnyc.org/wp-content/uploads/2025/03/2025-Weekly-Mass-Intentions-UPDATED-3.6.pdf}{historical January 1, 2026 listing}. Telephone: 212-736-8500.
\end{refcard}
\begin{refcard}[massred]{3 January --- St. Joseph's, Greenwich Village, 18:00}
371 Sixth Avenue at Washington Place. The parish publishes a Sunday 18:00 Mass with contemporary music. Arrive around 17:45; dinner follows nearby.\\
\href{https://www.stjosephgv.nyc/mass-confession-times}{Official Mass and confession schedule}. Telephone: 212-741-1274.
\end{refcard}
'''
s=s.replace(r'\end{document}',refs+'\n'+r'\end{document}');p.write_text(s)
# Update affected map folders from the current map, retaining all other days.
ns='http://www.opengis.net/kml/2.2';E.register_namespace('',ns)
def q(t):return '{'+ns+'}'+t
root=E.parse('ny_itinerary_map.kml');doc=root.getroot().find(q('Document'));fs=doc.findall(q('Folder'))
H='-74.0044,40.7233,0';ROCK='-73.9787,40.7587,0';PATRICK='-73.9750,40.7585,0';FRANCIS='-73.9902,40.7481,0';JOSEPH='-74.0004,40.7322,0'
def seq(day,rows):
 f=fs[day-1]
 for p in f.findall(q('Placemark')):f.remove(p)
 cs=[]
 for i,(time,label,kind,c,note) in enumerate(rows,1):
  style=f'pin-{kind}-{i}'
  if not any(x.get('id')==style for x in doc.findall(q('Style'))):
   template=next(x for x in doc.findall(q('Style')) if x.get('id','').startswith('pin-'+kind+'-'));new=copy.deepcopy(template);new.set('id',style);new.find('.//'+q('href')).text=f'http://maps.google.com/mapfiles/kml/paddle/{i}.png';doc.insert(2,new)
  pm=E.SubElement(f,q('Placemark'));E.SubElement(pm,q('name')).text=f'{i}. {time} {label}';E.SubElement(pm,q('description')).text=note or 'Planning time; restaurant and theatre positions approximate until booked. See itinerary PDF.';E.SubElement(pm,q('styleUrl')).text='#'+style;E.SubElement(E.SubElement(pm,q('Point')),q('coordinates')).text=c;cs.append(c)
 pm=E.SubElement(f,q('Placemark'));E.SubElement(pm,q('name')).text=f'Day {day} — schematic stop order (not navigation)';E.SubElement(pm,q('styleUrl')).text='#line-route';E.SubElement(E.SubElement(pm,q('LineString')),q('coordinates')).text=' '.join(cs)
seq(2,[('09:30','Sheraton Tribeca departure','hotel',H,''),('10:30','Rockefeller Center / Top of the Rock','sight',ROCK,''),('12:00','Lunch near Rockefeller Center','food',ROCK,''),('13:00',"Mass: St. Patrick's Cathedral",'mass',PATRICK,'Regular Sunday English Mass with music; reconfirm holiday-week schedule. Arrive 12:45. https://www.saintpatrickscathedral.org/faqs'),('14:00','Fifth Avenue / holiday windows','sight',ROCK,''),('15:30','Indoor break near Rockefeller Center','food',ROCK,''),('16:30','Early dinner near Radio City','food',ROCK,''),('18:00 arrival / 19:00 show','Radio City','show','-73.9799,40.7600,0',''),('After show','Sheraton Tribeca','hotel',H,'')])
seq(7,[('09:45','Brunch in Tribeca / Soho','food',H,''),('10:30','Soho browse','sight','-74.0020,40.7245,0','Short stroll if holiday shop openings are later.'),('12:00 PROVISIONAL','Mass: St. Francis of Assisi','mass',FRANCIS,'135 West 31st Street. January 1, 2027 schedule unverified. Noon is based on regular weekday schedule and historical January 1, 2026 listing. Reconfirm before booking around it. https://stfrancisnyc.org/mass-times/'),('14:00 TBC','First Broadway matinee','show','-73.9850,40.7580,0','Theatre location provisional until show chosen; walk from church around 13:00.'),('18:30',"Dinner in Hell's Kitchen",'food','-73.9900,40.7610,0',''),('After dinner','Sheraton Tribeca','hotel',H,'')])
seq(9,[('09:15','Sheraton Tribeca departure','hotel',H,''),('10:00','High Line','sight','-74.0075,40.7430,0',''),('11:15','Chelsea Market / lunch','food','-74.0053,40.7424,0',''),('14:00 TBC','Second Broadway matinee','show','-73.9850,40.7580,0','Theatre location provisional; confirm running time.'),('After show until 17:00','Times Square','sight','-73.9855,40.7580,0','Leave Midtown by 17:00 for Mass.'),('18:00',"Mass: St. Joseph's, Greenwich Village",'mass',JOSEPH,'371 Sixth Avenue. Published regular Sunday Mass with contemporary music; reconfirm holiday-week schedule. Arrive 17:45. https://www.stjosephgv.nyc/mass-confession-times'),('19:15','Dinner in Greenwich Village','food',JOSEPH,'Choose a restaurant near the church.'),('After dinner','Sheraton Tribeca','hotel',H,'')])
fs[1].find(q('name')).text='Day 2 — Rockefeller Center, Cathedral Mass & Rockettes'
fs[6].find(q('name')).text='Day 7 — Soho, St. Francis Mass & Broadway'
fs[8].find(q('name')).text='Day 9 — Chelsea, Broadway & Greenwich Village Mass'
E.indent(root,space='  ');root.write('ny_itinerary_map.kml',encoding='UTF-8',xml_declaration=True)
