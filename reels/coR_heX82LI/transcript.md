# Transcript — Why everyone is talking about FlightDeck #claude #ai #coding

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:10 | Speaker 1
I loaded FlightDeck into Claude code and had five sub agents audit its own source. This pane showed all five while they worked, plus every permission

00:09–00:21 | Speaker 1
check. I'll answer three things: what it shows, what it only guesses, and whether it's safe to install. One command line flag loads it for a

00:19–00:33 | Speaker 1
single session and nothing gets installed. The pane docks on the right, and the top box is the main loop: model, effort, permission mode, context, cost,

00:30–00:44 | Speaker 1
and your 5-hour and 7-day limits. Then the audit. Five explore agents, one per hook file. Past three agents, the cards turn into swim lanes on one time axis,

00:41–00:54 | Speaker 1
each with a running clock. The quickest took 15 seconds, the slowest 40. The pane put the whole audit at 95 cents. The gate strip is the reason to

00:52–01:06 | Speaker 1
install it. Every permission check gets one cell. My run had 17. Six allowed without asking, 11 cleared by the auto mode classifier, and zero denied. Press

01:04–01:15 | Speaker 1
F, S, or O in the pane, and you get the last five file, shell, or other checks. Some of it is a guess. Architect moments

01:13–01:25 | Speaker 1
are labeled inferred, and advice from a server-side advisor is encrypted, so the pane can count it but not show it. My run had no advisor, so that panel never

01:22–01:36 | Speaker 1
showed up. And per agent context isn't cost cuz the API has no per agent cost. As for safety, none of the five agents found a network request, a process

01:33–01:46 | Speaker 1
spawn, file access, or a model call. Claude's verdict? On this commit, it only watches. It does keep the start of your prompts in its own state. The docs

01:44–01:55 | Speaker 1
say that ends with the session. Claude wasn't so sure, so check before you put secrets in a prompt. Install FlightDeck if you run sub agents or auto mode, and

01:53–02:04 | Speaker 1
pin the commit you checked cuz mods are early access and an update can change it. Skip it for one plain session. If you only want the numbers, Claude HUD

02:02–02:10 | Speaker 1
puts them in your status line. Do you watch your sub agents while they work or just wait for the answer?
