# Transcript — Claude Makes 3D Animations Easy Now

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:11 | Speaker 1
Claude can make these incredible 3D animations, and it's really easy to do across tons of different styles. I'll show you exactly how you can make them

00:08–00:21 | Speaker 1
for yourself. It blows my mind how simple this is to do now. And to make it even easier, I actually created a huge free database with 37 copy-paste prompts

00:18–00:28 | Speaker 1
for different styles, plus the option to add a transcript where it will sync up perfectly to a voiceover. I'll show that, but I want to show you how to

00:26–00:37 | Speaker 1
create them from scratch without it first. I want to start with a quick explanation of how these work. A lot of the people

00:35–00:46 | Speaker 1
who decided to click on this probably saw my last Claude motion graphics video where I showed the technique of Claude drawing animations frame by frame with

00:44–00:54 | Speaker 1
JavaScript. I showed that across a bunch of styles, too. Those are really cool, but this is a different approach using Three.js. You don't need to understand

00:52–01:03 | Speaker 1
it to make these, but I always like to learn what's going on. Three.js is a free library written in JavaScript that makes it easier to create 3D animations

01:01–01:13 | Speaker 1
and graphics on the web. With the JavaScript 2D version I covered last time, the browser gives the code a flat blank rectangle and some drawing

01:11–01:22 | Speaker 1
commands. Then every frame gets painted from scratch like an animator drawing each cell. And if I want something to look 3D, the code has to fake it. It

01:20–01:30 | Speaker 1
will draw the three faces of a cube as flat shapes, and it'll shade one a little darker and paint a shadow underneath. With Three.js, the code

01:28–01:40 | Speaker 1
doesn't draw things, it describes a world. Like here's a box this size made of matte clay. Here's a lamp. Here is a camera with this lens. Then Three.js

01:38–01:49 | Speaker 1
works out what the camera would actually see. So it knows which surfaces catch the light, which parts of the scene are in shadow, and what's out of focus. Then

01:46–01:57 | Speaker 1
to animate, it moves the objects or moves the camera around and films the scene. So the shadows and the reflections and the depth all come from

01:55–02:06 | Speaker 1
the scene itself instead of being painted in. It's similar to what you do in Blender, not the same. And maybe I'll make a separate video on that, but I'm

02:03–02:17 | Speaker 1
focusing on Three.js here. It's a really adaptable approach. To make one of these, just tell Claude what to use and describe your scene. Use

02:14–02:27 | Speaker 1
Three.js to make a 15-second animated explainer on how closed-loop cooling works in a data center. I just send that off and now Claude's going to write the

02:24–02:35 | Speaker 1
code that builds the whole scene in 3D. It will set up the lights and a camera, then animate it to tell the story. That took about 12 minutes since I had it on

02:33–02:45 | Speaker 1
Fable with high effort, but here's what came back. That looks really solid and does a great job of getting across the information.

02:42–02:52 | Speaker 1
So it's easy as that to generate these. This one didn't have sound effects, but you can ask it to create them and it will. It just adds a little bit to the

02:50–03:00 | Speaker 1
generation time. But this one doesn't have a particularly unique style because I didn't specify any of the aesthetics. So it could look much better than this.

02:59–03:09 | Speaker 1
You can add all sorts of things to your prompts to guide it towards different aesthetics and explain the style you want. Or I already sent Claude off to

03:07–03:19 | Speaker 1
build out a bunch of different styles and make demo videos for each. And I sent Fable 5.2 off on that project. It used up a bunch of tokens so that you

03:16–03:27 | Speaker 1
don't have to. I've added it all to a 3D style atlas where you can just open one, enter your topic, click to copy the prompt, then paste it in and you're good

03:25–03:34 | Speaker 1
to go. It saves a lot of tokens when Claude has already built all the components of a style out like this rather than creating it all from

03:32–03:42 | Speaker 1
scratch. And these also include a whole JavaScript-based sound effects library so it can do all the sound design natively as well. I added a ton of

03:40–03:50 | Speaker 1
really cool styles in here. Some are adaptable to any scene. Some are a little more specific. There's a couple that work best as title screens, but

03:48–03:58 | Speaker 1
there's 37 total right now. You can access this for free at the first link in the description. I'll create something with this low poly style that

03:56–04:05 | Speaker 1
has a demo video of the water cycle. Looks awesome. Now I'm going to try something different. How about how volcanoes work?

04:04–04:16 | Speaker 1
And there is the option to add a voiceover. I'll show that in a minute. But for this one, that's all I need to enter. Then I click copy prompt,

04:12–04:19 | Speaker 1
paste it into Claude, and hit send. Here's what came back.

04:28–04:39 | Speaker 1
It [music] used that same low poly style but to describe how volcanoes work, and it looks awesome. Then I could reuse this same style for different animations

04:37–04:47 | Speaker 1
across one video so it all stays cohesive. And the reason it can do all this smoothly and consistently is it includes all the code to create it

04:45–04:56 | Speaker 1
within the prompt you copy. So it's a super long prompt, but you don't even have to look at it. And from here, since it's all code, it's really easy to make

04:54–05:04 | Speaker 1
any change you want to what unfolds in the scene or to fix any errors or to change the style. You can adapt any of these styles more to what you want to

05:02–05:13 | Speaker 1
use them for, like using your brand's colors or including recurring objects or characters. If you do modify it, once you're done iterating to a new style you

05:11–05:22 | Speaker 1
like, ask Claude to turn that into a skill. Then you can just call that skill rather than coming back to the style atlas every time you need it.

05:20–05:29 | Speaker 1
[music] So now I'll show you how to use this if you have a voiceover. Instead of recording one myself, I'm going to jump

05:27–05:39 | Speaker 1
into Google AI Studio. Just go to the model selection on the right, hit audio, then Gemini 3.8 Flash text-to-speech. Then paste in my script, and I'll just

05:37–05:47 | Speaker 1
use their default voice option, but there's a ton of really natural sounding voice options. I will switch it over to narration for the style though and have

05:45–05:55 | Speaker 1
it generate. That only takes a second, so I will download the results. Then I can drop that into Claude and ask for an SRT transcript from my audio. It will go

05:54–06:01 | Speaker 1
off and analyze it. Might take a minute, but then it gives me back the transcript with timestamps. And this has the timing

05:59–06:09 | Speaker 1
of each line because that will work for what I'm making. You can have it get more granular all the way down to the word-by-word timings if you need. Then I

06:06–06:18 | Speaker 1
will come back to the Style Atlas. I'll try this paper pop-up style. I'll switch over to with voice over and my topic will be a short history of talking to

06:16–06:28 | Speaker 1
computers. Then I paste in the transcript Claude gave me. Copy the prompt. I'll open a new chat and paste it in. Then I'm good to go.

06:25–06:36 | Speaker 1
That came back. Now there's an option to upload the voice over I have. So I just select that. Then here is the final result.

06:33–06:48 | Speaker 1
>> To talk to the first computers, you punched holes in cards and fed them in. Then came the keyboard. You could type, but only in the computer's own language.

06:45–06:58 | Speaker 1
Then the mouse and you could simply point at what you wanted. Then touch screens put all of it under your thumb. And now

06:56–07:07 | Speaker 1
you just say what you want in plain English. >> That worked perfectly. And there are so many more really cool styles in the

07:06–07:13 | Speaker 1
Style Atlas. I've been messing around with a lot of these. I could keep showing examples, but that's probably good to get it across. You can go play

07:12–07:20 | Speaker 1
around with it for yourself. Just browse through and check them out until you find one you like. Again, that is free at the first link in the description.

07:18–07:28 | Speaker 1
And if you already have a free Futurepedia account, you can actually just go to the resources section of the site then all the resources we make are

07:26–07:36 | Speaker 1
right there. And there's a ton of other awesome stuff on the site. We released a completely revamped version recently. It's all free, but creating an account

07:34–07:44 | Speaker 1
gives you access to a bunch of other features and the ability to save things plus all our resources and things like that. And I'm doing a bunch of testing

07:42–07:52 | Speaker 1
of different animation techniques and across different models to see which is best at what. I'll be making more videos on the results. Subscribe for that and

07:50–07:52 | Speaker 1
I'll see you in the next one.
