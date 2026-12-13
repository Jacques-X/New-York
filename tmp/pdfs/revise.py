from pathlib import Path
import re
p=Path('ny_itinerary.tex'); s=p.read_text()
def day(n, text):
 global s
 pat=r'\\dayheading\{'+re.escape(n)+r'\}.*?(?=\\dayheading|\\section\*\{Reference)'
 s,count=re.subn(pat,lambda m:text.strip()+'\n\n',s,flags=re.S)
 assert count==1,(n,count)
day('2',r'''
\dayheading{2}{Sunday 27 December 2026}{Midtown Holiday Icons}
\travel{07:30}{Walk from hotel to St. Peter's Church}{$\sim$20 min}{22 Barclay St; allow time to settle before Mass}
\evcard[massred]{08:00}{Mass --- St. Peter's Church}{Sunday time to reconfirm with the parish}{}
\evcard[foodorange]{09:00--10:00}{Breakfast / coffee break downtown}{An unhurried start after the travel day}{}
\travel{10:00}{Walk to Canal St; subway R to 49 St; walk to Rockefeller Center}{$\sim$40--50 min}{Uptown R; allow for station access and waiting}
\evcard[navy]{11:00--12:30}{Rockefeller Center / Top of the Rock}{Proposed ticket window; book the actual entry time}{Check dated price}
\evcard[foodorange]{12:30--13:30}{Lunch near Rockefeller Center}{}{}
\travel{13:30}{Walk to Fifth Avenue / St. Patrick's}{$\sim$5--10 min}{Nearby stops; allow extra time in holiday crowds}
\evcard[navy]{13:45--15:30}{Fifth Avenue, St. Patrick's Cathedral \& holiday windows}{Consolidated holiday browsing; cathedral access depends on services}{Free / shopping}
\evcard[tealc]{15:30--16:30}{Warm indoor break}{Sit down for coffee; keep the afternoon flexible}{}
\evcard[foodorange]{16:30--17:30}{Early dinner near Radio City}{}{}
\travel{17:30}{Walk to Radio City Music Hall}{$\sim$10--20 min}{Aim to arrive by 18:00 for security and seating}
\evcard[showpurple]{19:00}{Radio City --- \textit{Christmas Spectacular}}{Proposed curtain time; confirm booked performance. Arrive one hour early}{Check dated price}
\travel{After show}{Walk to 49 St; downtown R to Canal St; walk to hotel}{$\sim$40--50 min}{Use 49 St for the R, not Rockefeller Center station; check live service}
''')
day('3',r'''
\dayheading{3}{Monday 28 December 2026}{Statue of Liberty, Ellis Island \& Wall Street}
\travel{08:00}{Walk from hotel to Battery Park screening}{$\sim$35--45 min}{Allow an unhurried walk and time to locate the security entrance}
\evcard[navy]{09:00}{Statue City Cruises --- security entry}{The ticket time is for the security queue, not ferry departure. Book an early slot}{Check dated price}
\evcard[navy]{Morning--mid-afternoon}{Statue of Liberty \& Ellis Island}{Allow around 5--6 hours including queues, ferries and museum visits; return time flexible}{}
\evcard[foodorange]{During island visit}{Lunch / warm indoor break}{Eat on the islands; do not wait until the afternoon return}{}
\travel{Mid-afternoon}{Return ferry to Battery Park}{Variable}{Join the next available return sailing; no fixed onward museum booking}
\travel{After return}{Walk to Wall Street}{$\sim$10--15 min}{Optional if energy and weather allow}
\evcard[navy]{Around 16:00}{Wall Street / Financial District}{Short walk; 9/11 Museum, memorial and Oculus moved to January 4}{Free}
\travel{After sightseeing}{Return to hotel / Tribeca}{$\sim$25--35 min walk}{Rest before dinner; transit or taxi if preferred}
\evcard[foodorange]{18:30}{Dinner in Tribeca}{}{}
''')
day('5',r'''
\dayheading{5}{Wednesday 30 December 2026}{Natural History \& Central Park Skating}
\travel{09:00}{Walk to Canal St; uptown C to 81 St; museum entrance}{$\sim$45--60 min}{Door-to-door allowance; check live service}
\evcard[navy]{10:00--13:15}{American Museum of Natural History}{Choose favourite galleries; allow extra time for any booked special exhibition}{Check dated price}
\evcard[foodorange]{13:15--14:15}{Lunch near the museum}{A proper seated break before skating}{}
\travel{14:15}{Walk through Central Park to Wollman Rink}{$\sim$35--45 min}{Use park paths toward the southeast; shorten the outdoor walk if weather is poor}
\evcard[navy]{15:00--15:30}{Skating check-in \& skate rental}{Reserve the session and confirm its check-in instructions}{}
\evcard[navy]{15:30--17:00}{Wollman Rink skating}{Central Park Zoo moved to January 2}{Check admission + rental}
\travel{After skating}{Walk to 5 Av--59 St; downtown R to Canal St; hotel}{$\sim$45--55 min}{Dinner near hotel; check live service}
''')
day('6',r'''
\dayheading{6}{Thursday 31 December 2026}{Grand Central, Empire State \& NYE Cruise}
\travel{08:45}{Walk to Canal St 6; uptown to Grand Central}{$\sim$40--45 min}{Includes walking, waiting and station exit}
\evcard[navy]{09:30--10:30}{Grand Central main concourse \& Whispering Gallery}{}{}
\travel{10:30}{Walk to Empire State Building}{$\sim$20--25 min}{Allow time for check-in and security}
\evcard[navy]{11:00--12:30}{Empire State Building, 86th floor}{Proposed entry window; confirm booked time}{Check dated price}
\evcard[foodorange]{12:30--13:30}{Lunch near Empire State Building}{}{}
\travel{13:30}{Walk to 34 St--Herald Sq; downtown R to Canal St; hotel}{$\sim$40--50 min}{Holiday windows moved to December 27}
\evcard[tealc]{14:30--late afternoon}{Hotel rest \& change for the cruise}{Keep this buffer. Confirm dinner arrangements, boarding time and exact departure pier before booking transport}{}
\travel{Time to be confirmed}{Hotel to the booked cruise pier}{Depends on pier}{Choose the operator first; do not assume a Lower Manhattan departure}
\evcard[showpurple]{Evening--after midnight}{New Year's Eve Harbor Fireworks Cruise}{Advance reservation required. Confirm family eligibility, indoor seating, meals, boarding and disembarkation times}{\$150--\$350+ estimate}
\travel{After disembarkation}{Return to Sheraton Tribeca}{Depends on pier}{Choose walking, transit or taxi based on the actual dock; allow for NYE crowds}
''')
day('7',r'''
\dayheading{7}{Friday 1 January 2027}{Mass, Soho \& First Broadway Show}
\evcard[massred]{Morning --- time TBC}{Mass --- St. Peter's Church}{Confirm the parish's January 1 schedule; prefer a later morning service if available. Adjust brunch and shopping around Mass}{}
\travel{Before Mass}{Walk from hotel to St. Peter's}{$\sim$20 min}{22 Barclay St; add arrival margin}
\travel{After Mass}{Walk toward Tribeca / Soho}{$\sim$20--30 min}{Brunch venue to be chosen}
\evcard[foodorange]{Around 10:30}{Family brunch in Tribeca or Soho}{Timing flexible around confirmed Mass}{}
\evcard[navy]{11:30--12:30}{Short Soho browse / souvenir shopping}{Moved from departure day. Check holiday opening hours; shorten or skip if Mass runs later}{}
\travel{12:30}{Walk to Canal St; uptown R to Times Sq--42 St; theatre}{$\sim$45--60 min}{Aim to reach the theatre around 13:15--13:30}
\evcard[showpurple]{14:00 --- to confirm}{First Broadway matinee}{Show TBD --- \& Juliet / Stranger Things / Lion King. Confirm holiday schedule before booking}{\$80--\$200+ estimate}
\evcard[tealc]{After show}{Coffee / flexible indoor break}{Length depends on the selected production}{}
\travel{Before dinner}{Walk to Hell's Kitchen}{$\sim$10--20 min}{Restaurant to be chosen}
\evcard[foodorange]{18:30}{Dinner in Hell's Kitchen}{}{}
\travel{After dinner}{Walk to 42 St--Port Authority; downtown A/C to Canal St; hotel}{$\sim$35--45 min}{Check live service}
''')
day('8',r'''
\dayheading{8}{Saturday 2 January 2027}{Met Highlights, Central Park \& Zoo}
\travel{08:45}{Walk to Canal St 6; uptown to 86 St; walk to the Met}{$\sim$60--70 min}{Allow for the walk west to Fifth Avenue and museum entry}
\evcard[navy]{10:00--12:30}{The Metropolitan Museum of Art}{A focused highlights visit: choose two or three priority sections}{\$30 adult; \$17 student; 12 \& under free}
\evcard[foodorange]{12:30--13:15}{Lunch at the Met or nearby}{}{}
\travel{13:15}{Walk south through Central Park to the zoo}{$\sim$35--45 min}{Use park paths; weather permitting}
\evcard[navy]{14:00--15:30}{Central Park Zoo}{Moved from December 30. Confirm winter hours and book entry; optional if you prefer a longer Met visit}{Check dated price}
\evcard[foodorange]{15:30--16:15}{Warm cafe break}{Choose somewhere near the southeast corner of the park}{}
\evcard[navy]{16:15--17:00}{Optional Upper East Side browsing}{Stay near the southern end of the neighbourhood; avoid walking back to 86 St}{}
\travel{After browsing}{Walk to 5 Av--59 St; downtown R to Canal St; hotel}{$\sim$45--60 min}{Exact route depends on where you finish}
''')
day('9',r'''
\dayheading{9}{Sunday 3 January 2027}{High Line, Chelsea, Broadway \& Times Square}
\travel{07:30}{Walk from hotel to St. Peter's Church}{$\sim$20 min}{22 Barclay St; allow time before Mass}
\evcard[massred]{08:00}{Mass --- St. Peter's Church}{Sunday time to reconfirm with the parish}{}
\evcard[foodorange]{After Mass}{Breakfast / coffee}{}{}
\travel{Around 09:15}{Walk to Chambers St A/C; uptown to 14 St; walk to High Line}{$\sim$35--45 min}{Use A/C for 14 St--8 Av; the 1 train stops on Seventh Avenue}
\evcard[navy]{10:00--11:00}{The High Line}{Short out-and-back stroll from the Chelsea / Meatpacking end; weather permitting}{Free}
\travel{11:00}{Walk to Chelsea Market}{$\sim$10--15 min}{Exit near 15th/16th St}
\evcard[foodorange]{11:15--12:30}{Chelsea Market browsing \& lunch}{}{}
\travel{12:30}{Walk to 14 St--8 Av; uptown A/C/E to 42 St; theatre}{$\sim$35--45 min}{Aim to arrive around 13:15--13:30}
\evcard[showpurple]{14:00 --- to confirm}{Second Broadway matinee}{Show TBD; confirm exact Sunday curtain time}{\$80--\$200+ estimate}
\evcard[navy]{After show}{Times Square}{Moved from December 27; allow 30--45 minutes for lights and photos}{Free}
\evcard[foodorange]{Around 18:00}{Dinner in the theatre district}{Timing depends on show length}{}
\travel{After dinner}{Walk to 42 St--Port Authority; downtown A/C to Canal St; hotel}{$\sim$35--45 min}{Check live service}
''')
# Preserve flight cards verbatim while changing final-day sightseeing.
old=s[s.index(r'\dayheading{10\textendash 11}'):s.index(r'\section*{Reference')]
flights=old[old.index(r'\evcard[flightblue]{20:05}'):]
transfer=re.search(r'\\travel\{Connection\}.*?\n',flights).group()
flights=flights.replace(transfer,'')
arrival=re.search(r'\\evcard\[flightblue\]\{08:10.*?\n',flights).group()
flights=flights.replace(arrival,arrival+transfer)
day(r'10\textendash 11',r'''
\dayheading{10\textendash 11}{Monday 4 -- Tuesday 5 January 2027}{9/11 Museum, Departure \& Inbound Flights}
\evcard[tealc]{08:00}{Check out of Sheraton Tribeca}{Leave luggage with reception; keep essentials with you}{}
\travel{08:20}{Walk to 9/11 Museum}{$\sim$25--30 min}{Allow time for entry and security}
\evcard[navy]{09:00--12:00}{9/11 Museum}{Moved from December 28. Reserve morning entry; confirm January 4 hours}{Check dated price}
\evcard[navy]{12:00--12:45}{9/11 Memorial \& Oculus}{Short outdoor memorial visit and nearby Oculus; leave time for reflection}{Free}
\evcard[foodorange]{12:45--13:45}{Final relaxed lunch near World Trade Center / Tribeca}{}{}
\travel{13:45}{Walk back toward hotel}{$\sim$25--30 min}{Optional short browse only if time allows; main Soho shopping moved to January 1}
\evcard[tealc]{14:30--15:15}{Collect bags \& prepare for airport}{Arrange pickup; bring departure forward if traffic warrants}{}
\travel[Confirm fare]{15:30--16:00}{Taxi to JFK Terminal 8}{Allow 60--90+ min}{Target airport arrival around 17:00 for the 20:05 flight. Use the earlier end of the pickup window if traffic is uncertain}
'''+flights)
s=s.replace('Two slots remain open: the Day 7 matinee and the Day 9 evening show.','Two slots remain open: the Day 7 and Day 9 matinees (curtain times to confirm).')
s=s.replace(r'\$2.90',r'\$3.00')
s=s.replace('so nothing about getting from A to B is left vague.','with planning allowances rather than guaranteed journey times. Confirm live transit service, holiday hours and all ticketed entry times before travel.')
# Supplement retained Brooklyn day with rest and station walks.
s=s.replace(r'\evcard[navy]{14:30}{Free time --- DUMBO waterfront, Jane\'s Carousel \\& photo spots}{}{Free}',r'') if False else s
s=s.replace("\\evcard[navy]{14:30}{Free time --- DUMBO waterfront, Jane's Carousel \\& photo spots}{}{Free}",r'\evcard[foodorange]{14:30--16:30}{Warm indoor break \& early dinner in DUMBO}{Keep waterfront browsing short if cold; eat before travelling to Dyker Heights}{}')
s=s.replace(r'\evcard[navy]{18:00}{Dyker Heights Christmas Lights}',r'\travel{After subway}{Walk from 86 St to the lights}{$\sim$20--30 min}{Allow time to reach the residential display streets}'+'\n'+r'\evcard[navy]{18:00}{Dyker Heights Christmas Lights}')
s=s.replace(r'\travel{20:00}{Subway R to Canal St}{$\sim$45 min}',r'\travel{Around 19:30}{Walk to 86 St station}{$\sim$20--30 min}{Then take the northbound R}'+'\n'+r'\travel{Around 20:00}{Subway R to Canal St, then walk to hotel}{$\sim$60--75 min}')
p.write_text(s)
