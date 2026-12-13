from pathlib import Path
p=Path('ny_itinerary.tex');s=p.read_text()
a=s.index(r'\newcommand{\travel}');b=s.index('% ---- reference card',a)
s=s[:a]+r'''\newcommand{\travel}[5][]{%
\par\vspace{3pt}\noindent
\begin{minipage}{\linewidth}
\centering\footnotesize\sffamily\color{transitgray!30!black}
\textbf{#2}\ \textperiodcentered\ \textit{#3}\ \textperiodcentered\ \textbf{#4}%
\ifblank{#1}{}{\ \textperiodcentered\ #1}%
\ifblank{#5}{}{\\[1pt]{\scriptsize #5}}\par
\end{minipage}\par\vspace{3pt}
}

'''+s[b:]
s=s.replace(r'\bigskip\bigskip',r'\medskip').replace('before skip=5pt, after skip=5pt','before skip=4pt, after skip=4pt')
s=s.replace(r'\section*{Reference: Broadway Show Options}',r'\newpage'+'\n'+r'\section*{Reference: Broadway Show Options}')
# Keep return flights together on a dedicated page.
s=s.replace(r'\evcard[flightblue]{20:05}',r'\newpage'+'\n'+r'\section*{Return Flights --- 4--5 January}'+'\n'+r'\evcard[flightblue]{20:05}')
# Explain connection uncertainty without changing booked flight details.
s=s.replace('Free Heathrow inter-terminal transfer (bus, $\\sim$20--30 min); re-clear security at T4 departures --- allow the full layover','Confirm ticketing and baggage arrangements. Follow Flight Connections if eligible; if bags must be reclaimed, allow for immigration, re-check and security. Terminal transfer alone is not the full connection')
s=s.replace('Free Heathrow inter-terminal transfer train, $\\sim$5--10 min ride, then follow signs to T3 departures; allow time to clear security again','Confirm ticketing and baggage arrangements before travel. Transfer procedure depends on whether bags are checked through; allow time for any reclaim, re-check and security')
p.write_text(s)
