# Transcript — How to Make Viral Animated Shorts Using Claude (Full Workflow)

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:12 | Speaker 1
Look at these two videos. This one has 29 million views and it's not a one-off. That channel is brand new, and its last 80 shorts got over 200 million views.

00:10–00:21 | Speaker 1
The other one? That's mine. And no, it didn't come out of an AI video generator. Claude built it in 3D with code every single frame. In this video,

00:19–00:30 | Speaker 1
I'll show you exactly how I made this animated short, how I trained Claude on this style frame by frame, what went wrong, and how I fixed it, and how you

00:28–00:39 | Speaker 1
can get it too. You're going to get all of that for completely free. All right, let's get into it. If you've never seen this type of short, it's this. The

00:36–00:47 | Speaker 1
characters are 2D, but the world around them is 3D. So how do you train Claude to make this? First, you need references, a lot of them. I went to the

00:45–00:53 | Speaker 1
channel and had Claude download the last 20 shorts in this style, the ones that look this good. Now here's the thing. If

00:51–01:00 | Speaker 1
you just tell Claude to analyze a video, it won't look at every frame. It grabs a few here and there, but a normal video

00:57–01:08 | Speaker 1
runs at 30 frames per second, and you've probably seen this style all over your feed. Most of those look trash. The reason is the tiny stuff, micro

01:06–01:16 | Speaker 1
animations, a little camera move, a little shading, a little light. That's what makes it feel real, and you only catch that at 30 frames per second,

01:14–01:23 | Speaker 1
every single frame, every camera move, every little change in the light. So that's the main thing I told Claude, watch all of them at 30 frames per

01:21–01:33 | Speaker 1
second and check everything, the lighting, the contrast, the shadows, the movement, the effects, the cuts, everything. 20 shorts, about 18 minutes

01:30–01:42 | Speaker 1
of video, over 32,000 frames, and it came back with a rule book. So what's the actual workflow behind these shorts? It comes down to three layers, how the

01:40–01:50 | Speaker 1
script is engineered, how the visuals are constructed, and how Claude measured all of it. First, the script. To decode it, Claude needed the audio, and the

01:48–01:58 | Speaker 1
first time YouTube handed it the German dub, classic. So it pulled the original English track and transcribed all 20 itself, and every single one opens like

01:58–02:08 | Speaker 1
this. >> They buried a man alive with >> tied to his finger. He bet his life savings on the slowest horse in the race. A night paid a priest to forgive a

02:06–02:17 | Speaker 1
crime he hadn't committed yet. There's a button in the middle of town and nobody's allowed to press it. >> A paradox in the very first sentence. No

02:14–02:26 | Speaker 1
intro, no setup. Then it escalates. Then comes the pivot where the real reason comes out. Then the payoff. One last line and the twist lands. And there's a

02:23–02:34 | Speaker 1
signature move. 14 of the 20 flip into the explanation with the exact same two words. >> You see you see you see you see you see

02:32–02:42 | Speaker 1
>> And the delivery is relentless. Almost four words a second with basically zero dead air. Second, the visuals. The characters are flat, two-dimensional,

02:40–02:51 | Speaker 1
but they're lit like they physically exist in that world. They catch the key light and they cast real shadows. The world is real 3D geometry traced with

02:48–02:59 | Speaker 1
black ink outlines like a comic book. The colors are heavily saturated. Warm highlights, cool blue shadows. And the lighting follows the story. Warm and

02:57–03:07 | Speaker 1
bright while it sets things up, then a deep night blue right as the explanation begins. And the camera almost never cuts. 12 of the 20 have one hard cut or

03:06–03:16 | Speaker 1
none at all. Instead, the camera physically travels into the next moment. Third, and this is the real secret, how Claude analyzed all of it. It didn't

03:14–03:25 | Speaker 1
just eyeball it. It wrote its own measuring tool. Every two seconds of video became one contact sheet. 60 frames on a single image. 549 of them.

03:23–03:34 | Speaker 1
Then it tracked the camera with phase correlation, measuring how far the image shifts frame by frame. It flagged every hard cut and it measured the brightness,

03:32–03:42 | Speaker 1
the contrast, and the saturation of every shot. That's how it found that in about 80% of the frames the camera is almost perfectly still. Just tiny

03:40–03:51 | Speaker 1
drifts. So here's the tip. Don't ask Claude what it thinks of a video. Make it measure. You can't recreate an opinion. You can recreate a number. So

03:48–04:00 | Speaker 1
now I had the whole blueprint. Now the story. We made the same type of short, but with our own story. Same lighting, same camera, same cuts, same script

03:58–04:08 | Speaker 1
formula, just our own characters. My first topic was why time seems to slow down when you're in danger? But while Claude studied the 20, it noticed one of

04:06–04:19 | Speaker 1
them already covered the exact same experiment with 5.7 million views. So, we threw it out and picked a new story, one the channel had never told. 1831, 74

04:17–04:28 | Speaker 1
soldiers march across an iron bridge, all in step, and one end of the bridge drops into the river. Before writing a single word, Claude checked every fact,

04:26–04:36 | Speaker 1
the date, the number of soldiers, even how deep the river was, 2 ft. And that turned into the best joke in the whole short.

04:33–04:46 | Speaker 1
Luckily, the river was only 2 ft deep. Unluckily, the river was only 2 ft deep. Then it wrote the script with the exact formula from the 20, a paradox in the

04:43–04:56 | Speaker 1
very first line. 74 soldiers knock [music] down an iron bridge just by walking across it. Then it builds up, then you see, then the twist. After

04:53–05:03 | Speaker 1
that, Claude started building. At first, it used Blender, same as my very first test. Before any of this, I asked Claude

05:00–05:11 | Speaker 1
for a quick 5-second test just to see the look. Claude designed its own character, a little courier. It grabbed free 3D buildings, made flat cartoon

05:09–05:19 | Speaker 1
clouds, and matched the camera timing from the channel's frames. There was just one problem. On the third camera push, the camera flew right past the

05:16–05:28 | Speaker 1
character. So, for the bridge, Claude started in Blender again. It tested the inclines there and drew the whole cast in code, soldiers, an officer, people

05:25–05:36 | Speaker 1
from the town, a kid, and a parent. Then I had a hunch. Maybe these shorts are made with 3.js. That's 3D built with code right in the browser. Claude

05:34–05:47 | Speaker 1
checked the frames, flat characters standing in a real 3D world. 3.js can do exactly that. So, it moved everything over and Remotion turns it into a video

05:44–05:58 | Speaker 1
frame by frame. Then it built the world, 37 free 3D models, trees, rocks, flowers, market stalls, a cart, even a windmill. And every texture, the grass,

05:55–06:09 | Speaker 1
the cobblestones, the roofs, the water was painted by code. The characters got 14 different faces, laughing, whistling, nervous, shocked. Then the bridge, Two

06:05–06:16 | Speaker 1
towers, iron chains, and a deck 5m wide. 74 soldiers march across it, four side by side. Every step makes it bounce, and

06:14–06:25 | Speaker 1
the bounce keeps growing until it snaps. For the inclines, Claude wrote its own effect. It finds the edges in the 3D world and draws a black line on them.

06:22–06:34 | Speaker 1
About an hour after the switch, all 15 shots were working. 2025 frames. But before rendering any video, Claude checked still frames. Good thing it did.

06:32–06:42 | Speaker 1
In three shots, the camera was stuck inside a house. The trees were teal, and a chain was right in front of everyone's faces. While Claude was fixing that, I

06:40–06:51 | Speaker 1
put one of our frames next to the original, and it looked cheap. Here's what I told Claude. The original is colorful, high contrast. It looks

06:48–07:01 | Speaker 1
premium. Ours looks dull. So go analyze it frame by frame. Take your time. Use 10 agents if you have to. Just make it as close as you possibly can. And Claude

06:59–07:09 | Speaker 1
agreed. Ours looked cheap. Then it broke down exactly why. The original has black inclines on the whole 3D world. Ours had

07:06–07:18 | Speaker 1
almost none. Their colors are bold with long blue shadows and deep darks. Ours were pastel and flat. Their wood and stone look hand painted. You can see the

07:16–07:25 | Speaker 1
grain and the dark gaps between the planks. Ours were plain. Their backgrounds are blurry, so your eye goes straight to the character. Ours were

07:23–07:34 | Speaker 1
mostly sharp. And the characters, theirs have egg shaped heads and thin little limbs. Ours had perfect circle heads and chunky bodies. They look like clip art

07:32–07:43 | Speaker 1
pasted on top. And this is where it gets interesting. I asked for 10 agents. Claude used 12. And it didn't just throw them at the problem. It built a team.

07:41–07:53 | Speaker 1
Seven agents to study the gap. One for color, one for the inclines, one for light and shadows, one for textures, one for the characters, one for depth and

07:50–08:00 | Speaker 1
framing, and one for motion, the camera and the characters. Each one put the original frames next to ours and measured the difference. No guessing,

07:58–08:09 | Speaker 1
real numbers. An eighth agent worked on the sound. Then four more agents to rebuild everything. One for the camera, one for the world, one for the

08:06–08:17 | Speaker 1
characters, and one for the final look. But here's the problem. Four agents working on the same project can break each other's work. So, Claude gave each

08:15–08:26 | Speaker 1
one its own copy of the project, and each agent owned its own files. Nobody else could touch them. When they were done, Claude merged everything back file

08:24–08:35 | Speaker 1
by file. So, here's the tip. When you use a lot of agents, don't just split the jobs, split the files. Then I gave Claude 10 hours, 10 hours to learn this

08:33–08:44 | Speaker 1
style and make the finished video. Here's what the seven agents found. First, the ink lines. The original has black lines on almost three out of four

08:42–08:53 | Speaker 1
edges. On ours, the agent found zero. The ink effect was there, but the blur effect ran in the same step and wiped it out. And the blur itself, it was so weak

08:51–09:03 | Speaker 1
you couldn't see it anywhere. Next, the camera. Ours snapped from one spot to the next in three frames. The original glides over about 23 frames. Slow in,

09:01–09:12 | Speaker 1
slow out. Then the color. The original has no pure black anywhere. Ours went almost black, and at sunset their shadows are purple. Ours were brown. And

09:10–09:20 | Speaker 1
the characters, their bodies are three and a half heads tall. Ours were under three, and our arms and legs were five times too thick. But the agents also

09:18–09:28 | Speaker 1
found something I didn't expect. Some of our own notes were wrong. Remember the egg-shaped heads? The agent measured 38 of them. Their heads are actually

09:26–09:36 | Speaker 1
rounder than ours. Ours were the egg-shaped ones. And remember the measuring tool from the start? It said the camera is almost still 80% of the

09:33–09:46 | Speaker 1
time. It's not. The camera is moving in 65% of the frames, slowly pushing in. The tool just couldn't see moves that slow. And this is exactly the part other

09:43–09:56 | Speaker 1
tutorials skip. I found only two other tutorials on this style. One sells it inside an app, $67 a month or $97 for everything. The other one gives you a

09:54–10:05 | Speaker 1
few prompts, and it says your first results might not look as clean. So, here's how you can get mine. Everything from this video, every rule, and every

10:02–10:14 | Speaker 1
fix I saved as one skill for Claude, and I'm giving it away fully free on my GitHub. You get the whole repository with 5,000 images. The link is in the

10:12–10:22 | Speaker 1
description. So you don't have to do anything. Just install it and start making videos. Everything is already set up, so the output should be as polished

10:20–10:30 | Speaker 1
as it gets. And I'm going to keep uploading new things there. I'll keep updating it and making it better, and you get all of that for free. And here's

10:28–10:39 | Speaker 1
one more thing. I'm making a video on it tomorrow. This realistic 3D video. As you can see, I made it. That's my name on it. Here's something wild. Pull every

10:37–10:48 | Speaker 1
blood vessel out of your body and lay them in one straight line. Most people guess it would reach across a football field. Not even close. Your body hides

10:46–10:55 | Speaker 1
billions of microscopic tubes branching through every muscle, every organ, even your bones. [music] Lay them all out and the line would

10:53–11:04 | Speaker 1
leave your city, cross entire countries, stretch over oceans, and keep on going. [music] Scientists estimate about 100,000 km. That's enough to wrap around

11:02–11:13 | Speaker 1
the whole earth roughly two and a half times. Just so you know, I've never seen anything like this made with AI. Other people have made this style with Claude,

11:10–11:21 | Speaker 1
but not like this. I looked and I couldn't find a single tutorial that gets this close. If this showed up on your feed, you'd never guess AI touched

11:19–11:29 | Speaker 1
it. In that video, I'll show you exactly how I made it. How to animate a realistic face with an open source AI model. How to rig the character for free

11:27–11:38 | Speaker 1
on your own computer. How to make the world look real. How to cut the render from 7 and 1/2 hours to 1 hour. And how to render it smaller, then upscale it so

11:36–11:45 | Speaker 1
it renders as fast as it gets. You can find the skill and everything in the description. The link to the GitHub repository is right there, completely

11:44–11:53 | Speaker 1
free. That's all for today. Make sure to subscribe and like. And with this type of workflow, you can pretty much clone any style. Bye.
