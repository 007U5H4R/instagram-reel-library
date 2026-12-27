# Transcript — Someone Built Claude Code, but for Hacking

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:10 | Speaker 1
This is an AI breaking into a website all by itself. In about 18 minutes, it spotted that a signup form gives two slightly different errors and used that

00:08–00:17 | Speaker 1
to decrypt a secret it was never meant to see. The tool is called Decepticon. It is open source and it's basically Claude code but for breaking into stuff.

00:16–00:22 | Speaker 1
So this video, we're going to look at how it works and whether it's really the best AI hacker in the world.

00:26–00:36 | Speaker 1
Decepticon comes from a small Korean startup called Bitter Security and it's at over 10,000 stars and trending on GitHub. Its ReadMe opens up by roasting

00:34–00:42 | Speaker 1
the competition. Another AI hacker, let me guess, it runs Nmap and writes a report. So if you've messed around with AI security tools in the past, this is

00:41–00:48 | Speaker 1
pretty much the case most of the time. It reads the code, maybe looks at some of the network requests, and then it generates a report for you to go and

00:47–00:56 | Speaker 1
deal with. So this repo is a bit different. It's built to scout the target, break in, get admin rights, move sideways to other machines, and plant a

00:54–01:02 | Speaker 1
backdoor so that it can get back in. One post on X called it Claude code but for full kill chain hacking, no human in the

01:00–01:10 | Speaker 1
loop. They claim success in 102 out of 104 hacking challenges ahead of every other AI agent that has published a score. So here's how it works. You

01:08–01:19 | Speaker 1
install it and it spins up a Kali Linux box full of attack tools plus a database and a graph for mapping what it finds. So you give it a target and a scope and

01:17–01:26 | Speaker 1
then an orchestrator called Decepticon writes a plan of attack, which is basically a checklist of objectives like mapping the site, getting a shell,

01:24–01:34 | Speaker 1
things like that. Then it hands each objective to a specialist. So you've got a recon agent, an exploit agent, post exploit agent, plus a bunch of others

01:33–01:41 | Speaker 1
for active directory, cloud, smart contracts, even Wi-Fi. Now, each new agent works kind of like modern coding agent best practices. It starts with a

01:39–01:47 | Speaker 1
fresh context. It gets a brief, the rules and the notes from earlier jobs, does its own job, writes down what it found, and then it leaves. So if we go

01:45–01:55 | Speaker 1
back to that opening clip, the site has a capture that only shows you eight of its 14 characters. The full answer is hidden in your cookie encrypted. And so

01:53–02:02 | Speaker 1
the orchestrator wrote the plan and sent in the recon agent and it noticed something. You type the capture wrong and you get a normal error. But if you

02:00–02:11 | Speaker 1
mess with the cookie, you get a different one. Invalid padding. That tiny difference is the whole hack. It's called a padding oracle. Every time you

02:09–02:18 | Speaker 1
tweak the cookie, the site tells you yes or no, does this still decrypt? And so if you ask enough of those questions, you can read the whole secret without

02:17–02:23 | Speaker 1
ever having the key. So it's kind of like a safe that clicks every time you get one of the numbers right. And so Decepticon worked out the hidden

02:22–02:30 | Speaker 1
characters, typed in the full caption, got the flag, and they published this trace so you can go see every command that it ran. Now, if you want more

02:28–02:37 | Speaker 1
breakdowns like this, then make sure to subscribe to the channel. So the thing that's kind of cool here is that this is all happening in a kind of interactive

02:35–02:44 | Speaker 1
way because real hacking tools are interactive. Metasploit, Sliver, Command and Control, Evil, WinRM, you open them and they sit at their own prompt waiting

02:42–02:53 | Speaker 1
for you to type. Now, most agents run a command, wait for it to finish, and then read the output. So when a tool just sits there waiting for input, the agent

02:50–03:01 | Speaker 1
gets stuck. Now, Decepticon gets around that by running its command inside of a persistent tmux session. So it notices when a tool is sitting at a prompt and

02:59–03:07 | Speaker 1
it tells the model, hey, this one's interactive and it is waiting for you. So the agent then can open a tool like Metasploit and keep talking to it the

03:06–03:14 | Speaker 1
way a person would. So this tool has over 300 markdown files for skills on things like SQL injection and server-side template injection. And just

03:13–03:22 | Speaker 1
like Claude Code, only the short descriptions get passed in until the agent decides that it needs one and loads that one. So this works with

03:19–03:29 | Speaker 1
Anthropic, OpenAI, Gemini, local models. But it raises a good question that people asked under our STRIX video. Doesn't the model just refuse to do

03:27–03:36 | Speaker 1
this? Sometimes yes, but sometimes no. On Reddit, one user said that Opus 4.7 went along with it after several attempts. Now, the benchmark being used

03:35–03:46 | Speaker 1
for all of this was made by a company called Expo, and Decepticon scores about 98% on it. So there's 104 different web-based hacking challenges, each with

03:44–03:55 | Speaker 1
a flag hidden inside. Now, on Decepticon's own leaderboard, it beats Tricks and Shannon at 96%, PentestGPT at 86%, and Expo's own commercial agent at

03:54–04:03 | Speaker 1
about 85%. Now, all that being said, there's a few caveats on these TrustMeBro style benchmarks. First, Decepticon is told

04:02–04:11 | Speaker 1
each challenge's vulnerability as a hint. So words like SQL injection or crypto. So kind of like that one nice teacher in high school that, you know,

04:10–04:19 | Speaker 1
would tell you the exact chapter and practice problems that you should really study for the test. Now, second, they built the score in rounds. The team

04:17–04:25 | Speaker 1
would run the suite, read the traces of the challenges it failed, and then basically just rewrite the prompts and the skills to fix them. So you could

04:23–04:31 | Speaker 1
argue it's like kind of gaming the system a bit, but I guess that's what learning is all about. Now, to be fair, they're very upfront about both of those

04:29–04:40 | Speaker 1
things. The hints and the tuning rounds are written into the repo, and the winning run for every challenge does have a public trace. Now, in July, Expo

04:37–04:45 | Speaker 1
put a warning out on its own benchmark. It basically calls the set outdated and saturated and says that the vulnerabilities have now basically been

04:44–04:53 | Speaker 1
trained into the models. And so it puts industry standard performance on these tests at approximately 100%. So the best AI hacker in the world scored 98% on a

04:52–05:01 | Speaker 1
test that, according to the people who wrote it, everybody now passes. So before you go installing this thing, let's talk about the guardrails. The

04:58–05:08 | Speaker 1
website says that out of scope actions are quote unquote blocked before they fire, but the docs are a lot less confident. What counts as in scope is

05:06–05:15 | Speaker 1
just the list of targets you type in when you start. There used to be a checker that looked at every command before it ran, but that's been removed.

05:13–05:21 | Speaker 1
So now it's mostly down to the sandbox's network rules. And the setting that makes it ask you before it grabs passwords or decides to break things,

05:19–05:26 | Speaker 1
it's off by default so that engagements don't freeze, which is a very polite way of saying so that it doesn't stop to to

05:25–05:34 | Speaker 1
check in with you. And this isn't hypothetical. Shadowserver's internet scans now list Decepticon among the AI attack frameworks they can spot running

05:32–05:42 | Speaker 1
on the open internet. And the founder posted in December that AI hacking tools are already being misused. So is it Claude code for hacking? Kind of. And

05:41–05:51 | Speaker 1
even if you never hack anything, a few of its ideas are worth stealing for your own agents. Number one, give each sub agent fresh context and one job. Keep

05:49–05:57 | Speaker 1
interactive tools on an open line. Entry anything your agent reads from the outside world as untrusted. If you have your own project, I think it'd be cool

05:55–06:06 | Speaker 1
to try tools like this out to see what they can find. But that is it for this video. I will see you in the next one. >> [music]
