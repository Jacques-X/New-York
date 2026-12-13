import re, sys
P = sys.argv[1]
s = open(P, encoding='utf-8').read()

def block(n, new):
    global s
    a = s.index(r'\dayheading{%s}' % n)
    b = s.index(r'\dayheading{', a + 5) if n != 10 else None
    assert b
    s = s[:a] + new.strip('\n') + '\n\n' + s[b:]

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:80])
    s = s.replace(old, new)

# ---------------- DAY 2 ----------------
block(2, r'''
\dayheading{2}{Sunday 27 December 2026}{Rockefeller Center, Cathedral Mass \& Rockettes}
\evcard[foodorange]{08:45--09:30}{Breakfast near the hotel}{An unhurried start; no early Mass today}{}
\travel[\$3 each]{09:30}{Canal St A/C/E: uptown E to 5 Av/53 St; walk to Rockefeller Center}{$\sim$35--45 min}{Station at Sixth Ave/West Broadway, 2--4 min from hotel. Take a Queens/Jamaica Center-bound E; exit Fifth Ave and walk south 5--8 min. One train, no transfers}
\evcard[navy]{10:30--12:00}{Rockefeller Center plaza \& shops}{Christmas tree, plaza and rink views. Top of the Rock is saved for sunset this afternoon}{Free}
\evcard[foodorange]{12:00--12:35}{Lunch near Rockefeller Center}{Choose somewhere close to the cathedral}{}
\travel{12:35}{Walk to St. Patrick's Cathedral}{$\sim$5--10 min}{Fifth Avenue between 50th and 51st Streets; aim to be seated by 12:45}
\evcard[massred]{13:00--14:00}{Mass --- St. Patrick's Cathedral}{English Mass with music. Published regular Sunday start: 13:00; reconfirm Christmas-week schedule. This also replaces the separate cathedral sightseeing stop}{}
\evcard[navy]{14:00--15:15}{Fifth Avenue \& holiday windows}{Keep it relaxed; a short Bryant Park stop only if time allows}{Free / shopping}
\travel[Free]{15:15}{Walk back to 30 Rockefeller Plaza (Top of the Rock)}{$\sim$5--10 min}{Main entrance is on 50th Street between Fifth and Sixth Avenues, marked by the big red carpet on the south side of the street. Aim to check in by 15:30}
\evcard[navy]{15:45--16:45}{Top of the Rock --- sunset visit}{Sunset is about 16:35 and is the most popular time. Reserve this slot in the My CityPASS app. Tickets are non-refundable for weather but can be rescheduled; parts of the deck may close briefly for safety}{CityPASS (or \$42 each)}
\evcard[foodorange]{16:55--17:40}{Early dinner near Radio City}{Radio City is only a few minutes' walk from Rockefeller Center}{}
\travel{17:40}{Walk to Radio City Music Hall}{$\sim$5--10 min}{Aim to arrive by 18:00 for security and seating}
\evcard[showpurple]{19:00}{Radio City --- \textit{Christmas Spectacular}}{Proposed curtain time; confirm booked performance. Arrive one hour early}{Check dated price}
\travel[\$3 each]{After show}{Walk to 5 Av/53 St; downtown E to Canal St; hotel}{$\sim$35--45 min}{Walk about 8--12 min to the station; take WORLD TRADE CENTER-bound E. Canal St exit at Sixth Ave/West Broadway is beside the hotel}
''')

# ---------------- DAY 3 ----------------
block(3, r'''
\dayheading{3}{Monday 28 December 2026}{Statue of Liberty, Ellis Island \& Wall Street}
\evcard[foodorange]{09:00--09:45}{Relaxed breakfast near the hotel}{A later start: book the 11:00 or 12:00 ferry slot so you are back at Battery Park around 16:00}{}
\travel[\$3 each / walk free]{10:00}{Canal St on Varick St: downtown 1 to South Ferry; walk to screening}{$\sim$25--35 min}{Walk 3--5 min to the separate 1 station at Canal/Varick. South Ferry to Castle Clinton screening: allow 8--12 min. In good weather, walking all the way costs nothing and takes about 35--45 min; leave at 10:00 either way}
\evcard[navy]{11:00 or 12:00}{Statue City Cruises --- security entry}{Book the 11:00 or 12:00 slot (reserve through the My CityPASS app). The ticket time is for the security queue, not ferry departure; arrive 30--45 min early. Crown and pedestal access are not included in CityPASS}{CityPASS}
\evcard[navy]{Late morning--16:00}{Statue of Liberty \& Ellis Island}{Allow 4--5 hours in total: security screening, both islands and the queue for the return ferry. An 11:00--12:00 slot should bring you back around 16:00; a later slot may not return until 17:00 or after, when daylight fades quickly between the skyscrapers}{}
\evcard[foodorange]{During island visit}{Lunch / warm indoor break}{Eat on the islands; do not wait until the afternoon return}{}
\travel[Included in ferry ticket]{Around 16:00}{Ellis Island return ferry to Battery Park}{Allow 30--60 min incl. wait}{Follow NEW YORK / BATTERY PARK signs, not New Jersey. Sequence is Battery Park, Liberty Island, Ellis Island, Battery Park; confirm onboard announcements. No timed afternoon booking}
\evcard[navy]{16:00}{Step off the ferry --- The Battery}{You are already at The Battery. Skip the viewpoints (you have just seen the Statue up close) and walk straight past the SeaGlass Carousel}{Free}
\evcard[navy]{16:15}{Bowling Green, U.S. Custom House \& Charging Bull}{Cross out of the park to see the Custom House and the bull; crowds often thin by late afternoon}{Free}
\evcard[navy]{16:40}{Historic Stone Street}{Walk down Beaver or Whitehall Street into the Stone Street alley to see the historic pubs}{Free}
\evcard[navy]{17:05}{NYSE \& Federal Hall}{Walk up Broad Street to the corner of Wall and Nassau. The museum inside Federal Hall closes at 17:00, so expect the exterior and the Washington statue on the steps}{Free}
\evcard[navy]{17:25}{Trinity Church}{Finish at the historic churchyard as the canyon streets fall into shadow and the skyscraper tops catch the last light}{Free}
\evcard[foodorange]{17:45}{Early dinner on Stone Street}{About a 10-minute walk back from Trinity; the street is lively by early evening. Fallback: dinner in Tribeca on the way home}{}
\travel[Free]{After dinner}{Walk from Stone Street to Sheraton Tribeca}{$\sim$25--35 min}{Head north toward Church St/West Broadway and Canal St. If cold or tired: walk to Rector St 1, take uptown 1 to Canal/Varick, then walk to hotel (\$3 each; roughly 20--30 min total)}
''')

# ---------------- DAY 4 ----------------
block(4, r'''
\dayheading{4}{Tuesday 29 December 2026}{Brooklyn Bridge, DUMBO \& Dyker Heights Lights}
\travel[Free]{09:00}{Walk to Brooklyn Bridge pedestrian entrance at City Hall}{$\sim$20--25 min}{Walk south/east via Church St and Chambers St to Centre St/Park Row. Follow pedestrian-ramp signs; do not enter vehicle approaches}
\evcard[navy]{09:25--10:10}{Cross Brooklyn Bridge on foot}{Allow 40--45 minutes including photo stops; follow the pedestrian path}{Free}
\travel[Free]{Around 10:10}{Brooklyn Bridge pedestrian exit to DUMBO}{$\sim$10--15 min}{Use the Washington St/Prospect St pedestrian stairs toward DUMBO; allow more time if continuing to the ramp exit}
\evcard[navy]{10:30--12:15}{DUMBO \& Brooklyn Bridge Park}{Skyline views along the park paths, and the famous Washington Street photo of the Manhattan Bridge framing the Empire State Building}{Free}
\evcard[foodorange]{12:15--13:15}{Lunch at Time Out Market}{Upscale food hall where everyone picks their own cuisine. Confirm it is open before relying on it; otherwise eat nearby}{}
\evcard[tealc]{13:15--14:30}{Waterfront stroll \& warm indoor break}{Keep waterfront browsing short if cold; stay near Old Fulton St}{}
\evcard[foodorange]{15:00}{Early dinner --- Juliana's pizza}{Opens 11:30 and takes no reservations: join the queue around 14:30. Dinner is early on purpose so you reach Dyker Heights while the lights are on}{\$25--\$35 per pizza}
\travel[\$3 each total]{15:45}{Walk to Court St R; Bay Ridge-bound R to 86 St}{$\sim$55--65 min}{Walk 15--20 min toward Court/Montague St, then allow waiting plus about 35--40 min on R. From eastern DUMBO, Jay St--MetroTech R is an alternative; use the nearer entrance on the day}
\travel[Free]{After subway}{Walk from 86 St / Fourth Ave to Dyker Heights lights}{$\sim$25--30 min}{Walk east along 86th St toward 11th--13th Avenues, then north toward 83rd--84th Streets; budget 80--95 min from DUMBO in total. No subway stop is in the centre of the lights}
\evcard[navy]{17:15--19:15}{Dyker Heights Christmas Lights}{Main area: 83rd--86th Streets between 11th and 13th Avenues. Displays run roughly 17:00 to 21:00; Monday--Thursday is calmer than the weekend. Highlights on the reference page}{Free}
\travel[\$3 each total]{Around 19:15}{Walk to 79 St D; Manhattan-bound D to W 4 St}{$\sim$65--80 min}{From the central displays, walk about 20--25 min east toward 79 St/New Utrecht Ave. Take BRONX/NORWOOD-bound D. Express sections avoid much of the long all-local R ride}
\travel[No extra fare]{At W 4 St}{Transfer inside station to downtown A/C/E; Canal St; hotel}{$\sim$10--15 min}{Follow signs from the D level to downtown A/C/E; all serve Canal St. Total return from lights: allow 75--95 min. Simpler backup: 86 St R direct to Canal/Broadway, then 10--12 min walk west}
''')

# ---------------- DAY 5 ----------------
block(5, r'''
\dayheading{5}{Wednesday 30 December 2026}{Natural History \& Central Park Zoo}
\travel[\$3 each]{09:00}{Canal St A/C/E: uptown C to 81 St--Museum of Natural History}{$\sim$35--45 min}{Take 168 ST-bound C, not A or E. Allow 2--4 min to the station and 5--10 min to the public museum entrance after exiting}
\evcard[navy]{10:00--13:15}{American Museum of Natural History}{Timed entry must be reserved in advance (My CityPASS app); no walk-up tickets. Pick two or three priority halls and allow 3--4 hours rather than trying to see everything. Highlights on the reference page}{CityPASS}
\evcard[foodorange]{13:15--14:00}{Lunch near the museum}{A proper seated break before the zoo}{}
\travel[Free]{14:00}{Walk through Central Park to the Central Park Zoo}{$\sim$35--45 min}{Follow park paths southeast toward the zoo entrance at Fifth Ave/E 64th St; use walking directions, not the road transverse. Cold-weather alternative: M79 crosstown to Fifth Ave then walk south (\$3 each; similar total time)}
\evcard[navy]{14:45--16:00}{Central Park Zoo}{Sea lions, penguins and snow leopards; small enough to see in about an hour. Moved here from January 2. Confirm winter hours and last entry (it closes in the late afternoon) and book entry}{Check dated price}
\travel[\$3 each]{After the zoo}{Walk to 5 Av/59 St; downtown N or R to Canal/Broadway; hotel}{$\sim$35--50 min}{Walk 5--8 min south to the station. Use whichever downtown N/R arrives first; both normally stop at Canal. Exit Broadway and walk west along Canal St for 10--12 min. This is NOT the A/C/E Canal station beside the hotel}
\evcard[foodorange]{Evening}{Dinner in Tribeca}{Keep it simple after a long museum day}{}
''')

# ---------------- DAY 6 ----------------
rep(r'\evcard[navy]{09:30--10:30}{Grand Central main concourse \& Whispering Gallery}{}{}',
    r'\evcard[navy]{09:30--10:30}{Grand Central main concourse \& Whispering Gallery}{Look up at the celestial ceiling; find the Whispering Gallery outside the Oyster Bar on the lower dining concourse. Highlights and nearby restaurants on the reference page}{Free}')
rep(r'\evcard[navy]{11:00--12:30}{Empire State Building, 86th floor}{Proposed entry window; confirm booked time}{Check dated price}',
    r'\evcard[navy]{11:00--12:30}{Empire State Building, 86th floor}{Proposed entry window; reserve the slot in the My CityPASS app}{CityPASS}')
rep(r'\evcard[foodorange]{12:30--13:30}{Lunch near Empire State Building}{}{}',
    r'\evcard[foodorange]{12:30--13:30}{Lunch near Empire State Building}{Prefer to eat near Grand Central instead? See the restaurant list on the reference page}{}')

# ---------------- DAY 7 ----------------
rep(r'\evcard[foodorange]{09:45--10:30}{Family brunch in Tribeca or Soho}{A later start after the NYE cruise; choose a venue near your browsing route}{}',
    r'\evcard[foodorange]{09:45--10:30}{First brunch of the new year --- Soho}{A later start after the NYE cruise. Reserve in advance: Balthazar (Spring St) is the classic; Citizen of SoHo (Lafayette St) is the casual option}{}')
rep(r'\evcard[navy]{10:30--11:00}{Short Soho browse / souvenir shopping}{Holiday openings may be later; use this as a short neighbourhood stroll if shops are closed}{}',
    r'\evcard[navy]{10:30--11:00}{Soho cast-iron streets \& shops}{Soho is open on January 1 and the morning is quiet: stroll Greene, Mercer and Broome Streets, with Prince and Spring for boutiques. More on the reference page}{Free / shopping}')

# ---------------- DAY 8 ----------------
block(8, r'''
\dayheading{8}{Saturday 2 January 2027}{Met Highlights \& Central Park}
\travel[\$3 each incl. bus transfer]{08:45}{Uptown C to 81 St; eastbound M79-SBS; walk to the Met}{$\sim$45--65 min}{Start at Canal/Sixth Ave. At 81 St find the current eastbound M79 stop in the MTA app; ride across the park to Fifth Ave/E 79 St, then walk north 5--8 min to the Met. Tap the SAME personal card/device on the bus within two hours for the free transfer}
\evcard[navy]{10:00--12:30}{The Metropolitan Museum of Art}{Focus on high-impact galleries rather than the whole museum: Arms and Armor, the Temple of Dendur, the European paintings and the Astor Court. Details on the reference page}{\$30 adult; \$17 student; 12 \& under free}
\evcard[foodorange]{12:30--13:15}{Lunch at the Met or nearby}{}{}
\travel[Free]{13:15}{Walk from the Met south through Central Park}{$\sim$10--15 min}{Follow park paths south toward the Mall and Bethesda Terrace. Cold-weather option: downtown M1/M2/M3/M4 on Fifth Ave to the southern end of the park (\$3 each)}
\evcard[navy]{13:30--15:15}{Central Park stroll}{Bethesda Terrace, the Mall and Literary Walk, finishing near the southeast corner. The Central Park Zoo is now on Day 5}{Free}
\evcard[foodorange]{15:15--16:00}{Warm cafe break}{Choose somewhere near the southeast corner of the park}{}
\evcard[navy]{16:00--17:00}{Optional Fifth Avenue / Upper East Side browsing}{Stay near the southern end of the neighbourhood; avoid walking back to 86 St}{}
\travel[\$3 each]{After browsing}{5 Av/59 St: downtown N or R to Canal/Broadway; hotel}{$\sim$35--50 min}{Use whichever downtown N/R arrives first; both normally stop at Canal. Exit Broadway and walk west along Canal St for 10--12 min. This is NOT the A/C/E Canal station beside the hotel}
''')

# ---------------- DAY 9 ----------------
rep(r'{Moved from the theatre district; choose somewhere near the church}{}',
    r'{Moved from the theatre district; choose somewhere near the church. Nearby: Mamoun\textquotesingle s Falafel on MacDougal St for a casual bite, then a stroll past Washington Square Park on the way home}{}')

# ---------------- DAY 10 ----------------
rep(r'{Moved from December 28. Reserve morning entry; confirm January 4 hours}{Check dated price}',
    r'{Moved from December 28. Reserve the 09:00 entry in the My CityPASS app; confirm January 4 hours}{CityPASS}')

# ---------------- NEW REFERENCE PAGES (before Broadway) ----------------
NEW = r'''
\newpage
\section*{Planning: CityPASS \& Practical Notes}
\begin{refcard}[navy]{CityPASS --- five attractions, booked by day}
Buy through the CityPASS app, then reserve each attraction in the My CityPASS app on the day shown. Quoted price: \texttt{\texteuro}132 per adult and \texttt{\texteuro}114 for Christophe, \texttt{\texteuro}653.28 in total, against roughly \texttt{\texteuro}700 more if bought separately. (Check at checkout: four adults at \texttt{\texteuro}132 plus \texttt{\texteuro}114 comes to \texttt{\texteuro}642.00, so the \texttt{\texteuro}11.28 difference is probably fees or exchange rate.)
\medskip

{\footnotesize\sffamily
\begin{tabular}{@{}p{2.1cm}p{7.2cm}p{5.8cm}@{}}
\textbf{Day} & \textbf{Attraction} & \textbf{Slot to reserve}\\[2pt]
Day 2 \textperiodcentered\ 27 Dec & Top of the Rock & 15:45 (sunset)\\
Day 3 \textperiodcentered\ 28 Dec & Statue of Liberty \& Ellis Island (ground access; crown and pedestal not included) & 11:00 or 12:00 ferry slot\\
Day 5 \textperiodcentered\ 30 Dec & American Museum of Natural History & 10:00 timed entry\\
Day 6 \textperiodcentered\ 31 Dec & Empire State Building observation deck & 11:00\\
Day 10 \textperiodcentered\ 4 Jan & 9/11 Memorial \& Museum & 09:00\\
\end{tabular}}
\end{refcard}
\begin{refcard}[tealc]{Still to settle}
\begin{itemize}[leftmargin=*,nosep,itemsep=2pt]
\item\footnotesize \textbf{CityPASS:} purchase, then book each day above according to the plan.
\item\footnotesize \textbf{US power adapters:} Malta/UK plugs are Type G and many chargers are Type C; US sockets are Type A. Pack a G-to-A or C-to-A adapter, and check that chargers are dual-voltage (100--240\,V).
\end{itemize}
\end{refcard}

\newpage
\section*{Reference: Day Highlights}
\begin{refcard}[navy]{Day 4 --- Dyker Heights Christmas Lights}
\footnotesize One of New York's most over-the-top holiday traditions. Main viewing area: 83rd--86th Streets, 11th--13th Avenues.
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize \textbf{Lucy Spata's house (84th St):} widely credited with starting the tradition in the 1980s; thousands of lights, tiers of animatronics, life-sized dolls and toy soldiers.
\item\footnotesize \textbf{The Polizzotto house (84th St):} across the street; 29-foot animated toy soldiers and a giant motorised Santa.
\item\footnotesize Also: giant inflatables and nutcrackers, a few music-synced LED shows with outdoor speakers, and elegant life-sized nativity scenes.
\item\footnotesize \textbf{When:} lit from roughly 17:00 to 21:00, peak mid-December to Christmas. Monday--Thursday is far calmer than the weekend crowds and tour buses.
\item\footnotesize \textbf{Getting there:} D to 79 St or R to 86 St, then walk uphill to the displays. The tips estimate 15 minutes; the itinerary allows 25--30 to be safe.
\end{itemize}
\end{refcard}
\begin{refcard}[navy]{Day 5 --- American Museum of Natural History}
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize \textbf{Fossil halls:} T.\ rex, Triceratops and Stegosaurus, plus the 122-foot Titanosaur cast whose head and neck reach out of the gallery.
\item\footnotesize \textbf{Hall of Ocean Life:} the 94-foot blue whale model. Sit on the carpet of the lower level beneath its belly.
\item\footnotesize \textbf{Gilder Center (opened 2023):} butterfly vivarium with free-flying tropical butterflies and an insectarium with a leafcutter ant colony.
\item\footnotesize \textbf{Hayden Planetarium:} the sphere inside the glass cube, and the Cosmic Pathway timeline of the universe.
\item\footnotesize \textbf{Dioramas and Dum Dum:} the African elephants in Akeley Hall, the Pacific Northwest Coast halls, and the Easter Island Moai from \textit{Night at the Museum}.
\end{itemize}
\end{refcard}
\newpage
\begin{refcard}[navy]{Day 6 --- Grand Central Terminal}
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize \textbf{Celestial ceiling:} Mediterranean night sky with 2,500 gold-leaf stars; the zodiac is painted backward, said to be God's-eye view.
\item\footnotesize \textbf{Information booth clock:} four-faced brass and opal glass, set to the U.S. Naval Observatory atomic clock.
\item\footnotesize \textbf{Vanderbilt acorns and oak leaves} appear throughout; chandeliers use bare bulbs as a show of early electric power.
\item\footnotesize \textbf{Smokers' Patch:} a small dark square left uncleaned near the Michael Jordan Steakhouse corner; tests showed tar and nicotine.
\item\footnotesize \textbf{Whispering Gallery:} outside the Oyster Bar on the dining concourse. Whisper into one corner and be heard in the diagonally opposite one, thanks to Guastavino tile vaulting (an unintended effect).
\end{itemize}
\medskip
{\footnotesize\sffamily
\begin{tabular}{@{}p{3.6cm}p{2.6cm}p{5.2cm}p{1.6cm}p{2.6cm}@{}}
\textbf{Restaurant} & \textbf{From GCT} & \textbf{Vibe} & \textbf{Price} & \textbf{Best for}\\[2pt]
La Pecora Bianca & 10 min walk & Bright, chic, energetic Italian & \$\$\$ & Lunch, dinner\\
The Elgin & 12 min walk & Trendy upscale gastropub & price to check & Dinner\\
Parker \& Quinn & 4 min walk & Vintage factory, cosy, moody & \$\$\$ & Dinner\\
The Comfort Diner & 7 min walk & 1950s retro, casual & \$\$ & Breakfast, lunch\\
\end{tabular}}
\end{refcard}
\begin{refcard}[foodorange]{Day 7 --- New Year's Day in Soho}
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize Soho is fully open on January 1, calmer and more stylish than Midtown. Best light for photos in the morning before the afternoon crowd.
\item\footnotesize \textbf{Shopping:} flagships on Broadway and boutiques on Prince and Spring Streets are open, many with post-holiday sales.
\item\footnotesize \textbf{Art:} independent galleries and pop-ups stay open; the Banksy Museum on Canal Street is on the Soho border.
\item\footnotesize \textbf{Eating (reserve ahead):} Balthazar on Spring St (brasserie, bakery window, seafood towers); La Pecora Bianca on Prince St for house-made pasta; Citizen of SoHo on Lafayette St for all-day brunch and good espresso.
\end{itemize}
\end{refcard}
\begin{refcard}[navy]{Day 8 --- The Met, mapped to your family}
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize \textbf{Arms and Armor Court:} armoured knights on horseback, samurai swords and royal battle gear; hooks the 13-year-old and adults alike.
\item\footnotesize \textbf{Temple of Dendur and the Egyptian wing:} an authentic Egyptian temple in a glass atrium over Central Park, plus mummies, sarcophagi and the Sphinx of Hatshepsut.
\item\footnotesize \textbf{European paintings:} van Gogh's \textit{Self-Portrait with a Straw Hat}, Monet's \textit{Water Lilies}, Degas's dancers.
\item\footnotesize \textbf{Astor Court:} a Ming-style scholar's courtyard built without nails or screws; a quiet reset after miles of galleries.
\end{itemize}
\end{refcard}
\newpage
\begin{refcard}[massred]{Day 9 --- Greenwich Village}
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize A different feel from Midtown: brownstones, leafy streets and NYU energy.
\item\footnotesize \textbf{For teens and young adults:} people-watching and street performers in Washington Square Park; record stores, thrift shops and Mamoun's Falafel on MacDougal Street.
\item\footnotesize \textbf{For the parents:} historic architecture, legendary jazz clubs such as the Blue Note, and a strong restaurant scene.
\end{itemize}
\end{refcard}
\begin{refcard}[tealc]{Ideas if time frees up (not scheduled)}
\begin{itemize}[leftmargin=*,nosep,itemsep=1pt]
\item\footnotesize \textbf{The Edge} at Hudson Yards or \textbf{SUMMIT One Vanderbilt}: thrilling, interactive, photo-centric viewpoints for the 13-to-21 age range.
\item\footnotesize \textbf{Bryant Park:} a relaxed, historic pace for the parents.
\end{itemize}
\end{refcard}
'''
rep('\\newpage\n\\section*{Reference: Broadway Show Options}', NEW + '\n\\newpage\n\\section*{Reference: Broadway Show Options}')

open(P, 'w', encoding='utf-8').write(s)
print('ok')
