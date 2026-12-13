from pathlib import Path
p=Path('ny_itinerary.tex');s=p.read_text();a=s.index(r'\thispagestyle{empty}',s.index(r'\begin{document}'));b=s.index(r'\dayheading{1}',a)
cover=r'''
\thispagestyle{empty}
\begin{tikzpicture}[remember picture,overlay]
\begin{scope}[shift={(current page.south west)},x=\paperwidth,y=\paperheight]
\fill[paper] (0,0) rectangle (1,1);
\fill[navy] (0,0.425) rectangle (1,1);
\fill[foodorange!65!paper] (0.085,0.918) rectangle (0.145,0.922);
\node[anchor=west,text=paper!75!navy,font=\sffamily\fontsize{10}{12}\selectfont] at (0.17,0.92) {A FAMILY WINTER JOURNEY};
\node[anchor=north west,inner sep=0,text=paper,font=\sffamily\bfseries\fontsize{78}{80}\selectfont] at (0.08,0.88) {NEW};
\node[anchor=north west,inner sep=0,text=paper,font=\sffamily\bfseries\fontsize{78}{80}\selectfont] at (0.08,0.777) {YORK};
\node[anchor=west,text=paper!80!navy,font=\sffamily\fontsize{15}{18}\selectfont] at (0.085,0.655) {Christmas lights. City nights. A new year.};
\node[anchor=west,text=paper,font=\sffamily\fontsize{11}{14}\selectfont] at (0.085,0.614) {26 DECEMBER 2026 --- 5 JANUARY 2027};
% A geometric skyline, drawn as vector artwork for crisp printing.
\fill[paper!10!navy] (0,0.425) -- (0,0.49) -- (0.07,0.49) -- (0.07,0.53) -- (0.12,0.53) -- (0.12,0.50) -- (0.18,0.50) -- (0.18,0.55) -- (0.23,0.55) -- (0.23,0.51) -- (0.31,0.51) -- (0.31,0.535) -- (0.38,0.535) -- (0.38,0.49) -- (0.44,0.49) -- (0.44,0.53) -- (0.51,0.53) -- (0.51,0.50) -- (0.61,0.50) -- (0.61,0.56) -- (0.67,0.56) -- (0.67,0.515) -- (0.74,0.515) -- (0.74,0.54) -- (0.81,0.54) -- (0.81,0.485) -- (0.88,0.485) -- (0.88,0.525) -- (0.94,0.525) -- (0.94,0.49) -- (1,0.49) -- (1,0.425) -- cycle;
\fill[paper!23!navy] (0.03,0.425) rectangle (0.10,0.475);
\fill[paper!23!navy] (0.12,0.425) rectangle (0.18,0.495);
% Empire State-inspired stepped tower.
\fill[paper!35!navy] (0.205,0.425) -- (0.205,0.50) -- (0.218,0.50) -- (0.218,0.534) -- (0.231,0.534) -- (0.231,0.552) -- (0.241,0.552) -- (0.241,0.573) -- (0.25,0.573) -- (0.25,0.552) -- (0.26,0.552) -- (0.26,0.534) -- (0.273,0.534) -- (0.273,0.50) -- (0.286,0.50) -- (0.286,0.425) -- cycle;
\draw[paper!65!navy,line width=0.8pt] (0.245,0.57) -- (0.245,0.593);
\fill[paper!23!navy] (0.31,0.425) rectangle (0.365,0.48);
\fill[paper!23!navy] (0.39,0.425) rectangle (0.45,0.505);
\fill[paper!23!navy] (0.475,0.425) rectangle (0.53,0.468);
% One World Trade Center-inspired tapered tower.
\fill[paper!35!navy] (0.57,0.425) -- (0.59,0.565) -- (0.625,0.565) -- (0.645,0.425) -- cycle;
\draw[paper!65!navy,line width=0.8pt] (0.6075,0.565) -- (0.6075,0.602);
\fill[paper!23!navy] (0.67,0.425) rectangle (0.72,0.49);
\fill[paper!23!navy] (0.75,0.425) rectangle (0.815,0.51);
\fill[paper!23!navy] (0.84,0.425) rectangle (0.895,0.475);
\fill[paper!23!navy] (0.92,0.425) rectangle (0.98,0.50);
\foreach \xx in {0.135,0.158,0.405,0.429,0.768,0.794,0.936,0.959}{
 \foreach \yy in {0.445,0.462}{\fill[foodorange!55!paper] (\xx,\yy) rectangle +(0.006,0.004);}}
\draw[foodorange!65!paper,line width=1.1pt] (0,0.425) -- (1,0.425);
% Trip facts.
\node[anchor=north west,inner sep=0,text=navy,font=\sffamily\bfseries\fontsize{26}{28}\selectfont] at (0.085,0.393) {09};
\node[anchor=north west,inner sep=0,text=navy,font=\sffamily\bfseries\fontsize{26}{28}\selectfont] at (0.38,0.393) {02};
\node[anchor=north west,inner sep=0,text=navy,font=\sffamily\bfseries\fontsize{26}{28}\selectfont] at (0.675,0.393) {03};
\node[anchor=west,inner sep=0,text=navy!70,font=\sffamily\fontsize{9}{11}\selectfont] at (0.085,0.342) {NIGHTS IN NEW YORK};
\node[anchor=west,inner sep=0,text=navy!70,font=\sffamily\fontsize{9}{11}\selectfont] at (0.38,0.342) {BOROUGHS TO EXPLORE};
\node[anchor=west,inner sep=0,text=navy!70,font=\sffamily\fontsize{9}{11}\selectfont] at (0.675,0.342) {CHURCHES FOR MASS};
\draw[hairline] (0.085,0.315) -- (0.915,0.315);
\node[anchor=north west,inner sep=0,text=navy,font=\sffamily\bfseries\fontsize{10}{12}\selectfont] at (0.085,0.291) {YOUR BASE};
\node[anchor=north west,inner sep=0,text=navy,font=\fontsize{16}{19}\selectfont] at (0.085,0.266) {Sheraton Tribeca};
\node[anchor=north west,inner sep=0,text=navy!65,font=\sffamily\fontsize{9}{12}\selectfont] at (0.085,0.237) {370 Canal Street, Manhattan};
\node[anchor=north west,inner sep=0,text=navy,font=\sffamily\bfseries\fontsize{10}{12}\selectfont] at (0.51,0.291) {THE HIGHLIGHTS};
\node[anchor=north west,inner sep=0,text=navy!80,text width=0.405\paperwidth,font=\fontsize{11}{16}\selectfont] at (0.51,0.266) {Skyline views \& harbour crossings\\Broadway, Rockettes \& festive lights\\Museums, neighbourhoods \& quiet moments};
\draw[hairline] (0.085,0.18) -- (0.915,0.18);
\node[anchor=north west,inner sep=0,text=navy,font=\sffamily\bfseries\fontsize{9}{11}\selectfont] at (0.085,0.158) {INSIDE YOUR ITINERARY};
\node[anchor=north west,inner sep=0,text=navy!70,text width=0.83\paperwidth,font=\sffamily\fontsize{9}{13}\selectfont] at (0.085,0.133) {Day-by-day plans, travel allowances, meal breaks and booking notes.\\Flight details, Broadway choices and parish schedules are included.};
\node[anchor=west,inner sep=0,font=\sffamily\fontsize{8}{10}\selectfont,text=navy!80] at (0.085,0.075) {\swatch{flightblue}{Flight}\quad\swatch{massred}{Mass}\quad\swatch{navy}{Sights}\quad\swatch{foodorange}{Food}\quad\swatch{showpurple}{Show}\quad\swatch{tealc}{Hotel}};
\node[anchor=west,inner sep=0,text=navy!50,font=\sffamily\fontsize{8}{10}\selectfont] at (0.085,0.035) {MALTA \ \textperiodcentered\ LONDON \ \textperiodcentered\ NEW YORK};
\node[anchor=east,inner sep=0,text=navy!50,font=\sffamily\fontsize{8}{10}\selectfont] at (0.915,0.035) {WINTER 2026 / 27};
\end{scope}
\end{tikzpicture}
\null

'''
s=s[:a]+cover+s[b:];p.write_text(s)
