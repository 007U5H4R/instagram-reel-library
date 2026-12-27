# Transcript — Build an Animated iPhone App With Claude Code in 7 Prompts: Research to Launch Pack

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:11 | Speaker 1
In this video, you'll learn how to make an animated app like this just using Claude Opus 5.5. A lot of creators are using Hexfield to make animations like

00:09–00:18 | Speaker 1
these, but I wanted to show you what you can do just with Claude code and your Claude subscription. The app we are rebuilding is called Finch, which is a

00:16–00:29 | Speaker 1
self-care app where you look after a little pet by looking after yourself. It has got 4.9 stars from 769k ratings, and it's an editor's choice. And when I

00:27–00:37 | Speaker 1
recorded this, it was number 15 in health and fitness. So, I rebuilt it with my own pet and my own design. Claude actually came up with a name,

00:35–00:45 | Speaker 1
too, and it's running right on my phone. Claude did the research, it designed the pet, the logo, every screen, and then it

00:42–00:52 | Speaker 1
built it, and even tested the real app that you're looking at. Then, I'll show you how Claude makes your launch pack, which is a promo video for social media,

00:50–01:00 | Speaker 1
plus screenshots, and everything else the App Store asks for. I'll show you two ways to make money from it by building custom versions for small

00:58–01:08 | Speaker 1
businesses or putting it on App Store with a subscription. Every prompt that I use in this video is in my free newsletter, so you can just copy and

01:06–01:15 | Speaker 1
paste them straight into your own Claude code chat, and the link is in the description. Hey there, I'm Rahul. On this channel, I will show you how you

01:14–01:24 | Speaker 1
can build real things with AI step-by-step with the exact prompts that you can use. If that's useful to you, hit that subscribe button. Now, let's

01:22–01:32 | Speaker 1
get straight into it. Before we start, I wanted to show you how this actually works because it's much simpler than it looks. An app like this has two kinds of

01:30–01:40 | Speaker 1
animation. There's the interface, which is the screens, buttons, and the way things slide in. And there's the character, which is the pet that

01:37–01:48 | Speaker 1
breathes, blinks, and reacts when you tap it. The interface is very easy to build in code. The character is the hard part because if it is drawn the wrong

01:45–01:56 | Speaker 1
way, it moves like a stiff puppet. We don't want that. The trick is to design the character for the code from the start with round, chunky shapes and

01:54–02:05 | Speaker 1
separate parts that can move on their own. And Opus can actually animate them both. It starts with two things, the App Store link of the app and the screen

02:03–02:14 | Speaker 1
recording of it on the phone. In step one, Claude Code does the research. It reads the App Store page and watches your screen recording, then goes through

02:11–02:23 | Speaker 1
what real people say in the reviews. It all saves that in one file called research.md along with a folder of stills which are just screenshot it

02:20–02:31 | Speaker 1
pulls out of your video. In step two, Claude Design takes that research and draws an original pet a logo for your app. Claude Design is Anthropic's design

02:29–02:39 | Speaker 1
tool. I find it easy to use right inside Claude Code by typing in {slash} design. Then it gives you three design directions and I pick the one that I

02:37–02:48 | Speaker 1
like. In step three, it will show you three styles for the app built around that pet with different colors, fonts, and buttons. I pick one again and this

02:46–02:56 | Speaker 1
is the step that makes the app look like mine and not like the original one. In step four, it designs every screen in that style and links them together into

02:54–03:05 | Speaker 1
a prototype which is basically a clickable version of the app that I can tap through in the browser. Then step five, Claude Code turns that design into

03:02–03:15 | Speaker 1
real phone app with a tool called Expo and it opens on the phone in a free app called Expo Go. In step six, Claude Code will test the app at every iPhone size.

03:12–03:23 | Speaker 1
It writes down every problem, fixes them one by one, and keeps testing from scratch until a full round comes back clean. Then you check few things only a

03:21–03:31 | Speaker 1
real phone can show like the tilt. And in step seven, Claude Code makes your launch pack. That's a promo video for social media plus screenshots,

03:29–03:39 | Speaker 1
description, the privacy policy, and everything else that App Store will ask for ready for you to upload. It even records your app by itself for this and

03:37–03:48 | Speaker 1
it uses royalty free music instead of making its own. So it's seven prompts in total all inside one Claude Code chat and one folder. And the only thing you

03:46–03:59 | Speaker 1
pay for this build is your Claude Code subscription. If you don't have Claude Desktop yet, you can just go to claude.com/download

03:56–04:07 | Speaker 1
and then click on download for macOS or Windows. So once downloaded, you just need to sign in and you would need a pro or a max plan because Claude design and

04:05–04:14 | Speaker 1
Claude code is not available in the free plan. So, once you have signed in, you just need to go into the code tab and then click on new and then you need to

04:13–04:21 | Speaker 1
select the project folder. So, for this project, I've selected the build folder. Once you're done, you need to select the

04:18–04:30 | Speaker 1
model that we will be building it on. So, I've selected Opus 5.5 on high effort. The next thing that we will be doing is to select the app that you

04:27–04:36 | Speaker 1
would like to rebuild. So, in this case, I've got an app called Finch which is a self-care pet app. So, I've got the URL

04:34–04:44 | Speaker 1
here. You just need to go into your phone and then open App Store and then search for this app that you would like to rebuild and then download it. Once

04:42–04:51 | Speaker 1
you have downloaded it, you would just need to screen record the whole app just like how you would use the app basically. So, once you have screen

04:50–05:00 | Speaker 1
recorded the whole app, you would just need to save the MP4 file of the screen recording in your project folder. So, this is the one that I've recorded. So,

04:58–05:11 | Speaker 1
I would just quickly go through the recording. So, I have used the app just like how a normal user would clicking through all the screens, going through

05:08–05:18 | Speaker 1
all the menus while recording them. So, you would just need to spend a few minutes to go through all the screen and then save this as an MP4. So, this will

05:16–05:29 | Speaker 1
be accessed by Claude code to rebuild the app. The next thing that you would need to do is basically to download the app called Expo Go in your phone. So, we

05:26–05:37 | Speaker 1
will be using this app to basically test the app that we build. So, you just need to go into your App Store and then search for Expo Go and then install it.

05:35–05:44 | Speaker 1
And then once you have installed, you will need to sign up and then sign in with your account. So, once you have done that, that is all that you

05:42–05:53 | Speaker 1
required. Now, back to Claude code session. So, again, I've selected the build folder which is my project folder and I've got

05:51–06:02 | Speaker 1
the screen recording of the app that we are going to rebuild and then I would just paste this prompt. I will get the URL of the app that we will be

06:00–06:11 | Speaker 1
rebuilding. So, you can have your own app link. So, in this video, we'll be rebuilding the app called Finch. So, I will just paste the link here. So, in

06:09–06:20 | Speaker 1
this prompt, I've said that I wanted to build my own version of the app, and I've given the link of the app. Then, firstly, I've asked it to read the App

06:18–06:30 | Speaker 1
Store page and work out what the app does, who is it for, and how it makes money, and what actually keeps people coming back every day. Second, I asked

06:27–06:38 | Speaker 1
it to watch the screen recording of the app, which is in the project folder. And I've asked it to go through every moment, save a still image of every

06:35–06:46 | Speaker 1
screen, and a short run of stills for every animation. And I've also said that if you need a tool to watch the video, and it is not installed, and I've asked

06:44–06:55 | Speaker 1
it to install it. Third, and this is the important part, so I've said actually people say about the app. So, I've asked it to go through the App Store reviews

06:52–07:04 | Speaker 1
and other public places where people actually talk about this app, and also to note the date on each one. And I've also asked it to tell me what people

07:02–07:15 | Speaker 1
love and what they actually complain about. So, our version keeps good parts and fixes the bad ones. And I've asked it to pull everything in one file called

07:12–07:23 | Speaker 1
research.md in this folder. And finally, I've said, "Don't design or build anything yet." And I've just asked it to do the research first. So, once you're

07:21–07:30 | Speaker 1
ready, just hit on enter. So, Claude now actually started to look through the app link and then also the recording. So, it

07:28–07:40 | Speaker 1
basically went through the whole video and then save each screen as a screenshot in one image. So, here it goes. So, we have got like all the

07:37–07:50 | Speaker 1
screens in about 20 images, which Claude can use as a reference to rebuild the app. Then finally, it wrote me a research.md and the stills are also in

07:47–07:58 | Speaker 1
this folder. So, here's the research.md file. So, firstly, it got the information about the app itself, who it is developed by, and then the category.

07:56–08:08 | Speaker 1
It also got to know the award that it got, and then what the description says, all the listed features, and the in-app purchases, privacy label, and the short

08:06–08:17 | Speaker 1
answer on what it does, and who is it for and how it actually makes money and all the other details. And here's the important part. What is the thing that

08:15–08:26 | Speaker 1
brings people every day, everything. And then it also compare the recording as well. So it has got a tabular column. So it listed the timestamp and the screen

08:24–08:35 | Speaker 1
and what is it actually on it. And it also has got an onboarding quiz, which is also noted here. So what is in the home screen, what are the different

08:33–08:46 | Speaker 1
menus, everything. And also it has got a description of the motion, shapes, colors, everything else. And also deep analysis on the UI motion and what's the

08:43–08:58 | Speaker 1
triggers, what moves and the timing, how is the feel, frames, everything. And finally it has got a section for what real users say. It's got like 948

08:54–09:08 | Speaker 1
reviews between 2021 and 2026. And it also found the reviews on Google Play Store and also Trustpilot. And here's a section of what people actually love

09:05–09:17 | Speaker 1
about the app and what people actually complain about. So we need to basically look for the goods and bads when we build the app and how the mood changed

09:14–09:24 | Speaker 1
over time and what are the upgrades that has been done. And out of all this data, it has given the five things that matter

09:22–09:34 | Speaker 1
most for our version. And we have got all the points here, which is great. So everything is in the research.md file. Next, it also stored those stills in the

09:32–09:42 | Speaker 1
stills folder. It has got the animations and all the screens, everything in JPG format. For example, this one, which is pretty cool.

09:43–09:54 | Speaker 1
So the next thing we would be doing is to basically ask Lord Coda to read research.md file and look at the images in the stills folder. Now we would be

09:52–10:04 | Speaker 1
asking it to design a character and the logo for our own version of this app. And I've asked it to make a original pet of our own. Don't copy the character,

10:01–10:13 | Speaker 1
their name or the logo. And the pet will be drawn and animated in code. Remember we don't want to use video generation tools like Xfield. So I've asked it to

10:11–10:22 | Speaker 1
make it simple, round, and chunky shapes. And I've also asked it to show the pet in every mood so that we can come up with our own taste at our best

10:20–10:31 | Speaker 1
interest, which is based on our research. So, at least I wanted resting, happy, sleepy, and reacting when I actually tap

10:28–10:40 | Speaker 1
on it. For each mood, I wanted it to show how it actually moves like a soft breathing loop, blinking, squash, and stretch bounce, and so on. Then I've

10:38–10:51 | Speaker 1
asked it to design the app logo as well. A pet's face, an app icon, plus the app's name. And I've asked it to give me like three different directions and

10:47–11:00 | Speaker 1
label it as 1 2 3, and each one gets its own pet, its own name, and the logo side by side so I can actually see it and pick one. And I've also mentioned that

10:58–11:11 | Speaker 1
don't start designing the app yet. So, what Cloud Code actually gave me are three artifacts. So, one is called Tint, and it has got the animated character,

11:08–11:20 | Speaker 1
and then how the mood is set, and how the logo looks, and also the separate parts of the character, and the mood board, and so on. And I've got another

11:18–11:29 | Speaker 1
one called Hearth, which is like a fireball kind of a animation. So, it has got a mood board as well, and the character is basically resting, curious,

11:27–11:39 | Speaker 1
happy, energized, and so on. And then I've got another animated character called Snug, and this is also pretty cool. It's purple style, and this how

11:36–11:45 | Speaker 1
the app logo looks, all the other mood board as well, which is pretty cool. So, you'll get something like this, and you would need to pick one of these,

11:44–11:52 | Speaker 1
whichever you like. So, I'll go with direction one because I think it's pretty cool, but you can go with your own thing.

11:53–12:04 | Speaker 1
So, I actually picked direction one, and in the same prompt, I had asked it to build me a visual style for direction one. So, once I've told my taste, which

12:02–12:13 | Speaker 1
is direction one, it actually built three visual styles for the home screen. So, I've got three options here. So, one is like a sunlit Bento style, and then

12:11–12:22 | Speaker 1
the other one is night and greenhouse and then the other one is sticker club. So, I can just have a look at it and then pick one style that I really like.

12:20–12:31 | Speaker 1
So, if you don't like any of these three styles, you can just give some reference images that you find on Dribbble and ask

12:27–12:40 | Speaker 1
you to build in that same thing. So, the next thing that you would need to do is to basically ask lot code to design based on the style that you pick.

12:38–12:49 | Speaker 1
So, I've just pasted this prompt and then I would just edit the style I like. So, I would like the style A. So, I've asked it to use the style for every

12:47–12:58 | Speaker 1
screen from here and then read the canvas first including the changes that I've made and keep working on the same canvas. Now, I've asked it to design

12:56–13:09 | Speaker 1
every screen of our app using the research.md and the stills. Follow the same flow as the original from the first time someone opens an app to the main

13:06–13:18 | Speaker 1
screens they use every day but in our own style. And I've specifically mentioned that it shouldn't look like this screen and I've asked it to use our

13:15–13:27 | Speaker 1
own pet name and words. I've also asked it to put the pet on every screen wherever the research says that the character shows up in the right mood for

13:25–13:36 | Speaker 1
that moment. Then I've asked it to fix the problems people complained about in reviews wherever design can fix them. And I've asked it to start with the main

13:34–13:45 | Speaker 1
flow and tell me the screens that you left and I've said put every screen on the canvas and then link them into clickable prototypes on the same canvas

13:44–13:55 | Speaker 1
so I can actually tap through it in my browser or phone size screen. I've also asked it to recreate every animation from the recording in our own style with

13:52–14:06 | Speaker 1
smooth easing and not nothing that snaps or jumps and make the pet move in each mood the way we designed it. I've said don't build the actual app yet. And then

14:04–14:13 | Speaker 1
I would just hit this prompt. Then after a while I've got this beautiful canvas with all the screens of the app straight

14:11–14:21 | Speaker 1
in here for me to review. So, I'll just click on maximize and there you go. I'll just zoom in. So, here's the onboarding

14:18–14:30 | Speaker 1
section. So, starting with signing up and then up the seed and then naming the pet and then giving it the name and the all the other questions. And once you

14:28–14:41 | Speaker 1
are signed in, these are the screens that users would use every day and all the screens that we researched and planned is in here. And I've also got

14:38–14:49 | Speaker 1
another page where it has got what reviewers complained about and how actually tend, which is our app that fixes it, which is pretty cool, which is

14:47–14:58 | Speaker 1
really an important part because we are not just building their own app. We are actually finding the problems with they have and then making sure that the app

14:56–15:07 | Speaker 1
that we rebuild doesn't have those problems. And this is the animation and this is the name and this is the menu bar. So, I'm pretty happy with it. But

15:04–15:17 | Speaker 1
if you want any changes, you can just ask Cloud Code to basically change whatever you want. So, I will just go ahead and give this

15:15–15:27 | Speaker 1
prompt. So, the prompt is basically to build the actual app based on the finalized design. Here's a summary of the prompt. So, I've set it to build our

15:24–15:33 | Speaker 1
own design as a real iPhone app that can open in my phone. So, if you're building it for Android, you can just say it is

15:31–15:43 | Speaker 1
an Android app. That's the whole difference. And also the language that is built also needs to be changed. But for this example, I'm just showing you

15:40–15:53 | Speaker 1
the iPhone app. So, firstly, I've asked you to read the latest version of the design canvas, which is the one that we just saw. And then also the research on

15:51–16:02 | Speaker 1
MD and the stills. And I've asked you to make an app in the new folder inside this one named after our app. And I've also asked it to use the Expo, which is

15:59–16:12 | Speaker 1
React Native with TypeScript. So, we just need to ensure that it opens in Expo Go because only then we can test it in our real phone. And I've asked it to

16:09–16:22 | Speaker 1
match the design as closely as you can, every screen and also the flow between them. And in the home screen, make a pet react when I actually tap on it, and

16:19–16:30 | Speaker 1
lean and a slight little when I tilt my phone. Also, ask it to save everything on the phone, so my progress can still be there. And if something needs

16:28–16:39 | Speaker 1
installing, I've asked it to install it just to make sure that it has got everything it needs to build the app. And I've also said that to open the app

16:36–16:48 | Speaker 1
on my iPhone, Expo needs me to sign in with my free Expo account on this Mac. And when you're done, start Expo dev server for the Expo Go in the terminal

16:45–16:57 | Speaker 1
panel beside our chat. So, I've asked it to provide me a QR code, which I can basically scan in my phone, and then it will automatically open the app that we

16:54–17:06 | Speaker 1
built. So, now it's starting to build one by one, and we've got that working. So, we just need to wait for a few minutes. So, before it start the server,

17:04–17:15 | Speaker 1
it needs to me to sign in to Expo. So, I would just need to run this in my terminal, just click on play, and then it will ask me to sign in to Expo Go,

17:13–17:26 | Speaker 1
which I did. So, it's finally built. So, the next thing that we would need to do is basically to open the Expo app Expo in our phone, and then open camera, and

17:24–17:39 | Speaker 1
then I would just scan this QR code, and then boom. So, I've got the app in my phone now, which is pretty cool. So, I would just use the app myself, but

17:35–17:46 | Speaker 1
I don't want to find bugs myself. So, I would outsource that to Cloud Code as well. So, I've asked Cloud Code to do the end-to-end functionality testing.

17:44–17:55 | Speaker 1
So, here's the prompt for that. Now, test our app properly like a tough tester would, whose job is to find everything that's wrong with it. So,

17:53–18:05 | Speaker 1
firstly, I've asked it to fit out to every size of an iPhone, right from smallest to the biggest, and then run the app in web preview on this Mac, open

18:02–18:13 | Speaker 1
the browser, and then set it to each phone size. And if you have Xcode installed in your Mac, you can also run it in the iPhone simulator. I've asked

18:11–18:23 | Speaker 1
it to go through every screen, every button, every functionality that we have from first time someone opens the app to the see the screens they use every day.

18:21–18:33 | Speaker 1
Tap on everything. Look for bugs, crashes, dead ends, where it gets stuck, and everything. Then test it hard. Tap fast, and tap the same thing twice. All

18:31–18:42 | Speaker 1
the cases, basically. I've asked you to do a thorough testing, and then I've asked you to save as a screenshot for every size in a folder called test

18:40–18:51 | Speaker 1
shots. Then I've asked you to write every problem you find in a file called test report.md. This is what actual tester would do. Then I've asked you to

18:49–19:00 | Speaker 1
fix one at a time, starting with the worst, and then check each fix before you move on. And importantly, I don't want to mess up with the design, so I've

18:58–19:08 | Speaker 1
just set it to keep the design as it is. And when it's done, I wanted it to test everything again by not assuming [clears throat] that everything is

19:06–19:17 | Speaker 1
right, because Claude code sometimes, you know, it would not look into each and every functionality. It would just assume that it previously worked fine,

19:15–19:27 | Speaker 1
so it will work this time as well. So, I don't want to do that. I wanted to test it again from scratch as if everything is not right. So, that's all. It's a

19:25–19:36 | Speaker 1
huge prompt, but you know, it will save you a lot of time in the future, because I don't want to spend a lot of time browsing my phone, and then finding

19:34–19:47 | Speaker 1
bugs. Yeah, so I wanted Claude to do that. And then you just press on enter. Now, so it's actually started running it from iPhone SE, iPhone 11, and up to

19:44–19:54 | Speaker 1
iPhone 18 Pro Max, plus a foldable UI as well, which is the latest one. So, it's checking all the models that we have. So, we've got screenshots of the

19:53–20:03 | Speaker 1
testing, which I've asked you to put it in the test folder. You can review as well. So, then round one is done. So, next it's running the motion test and

20:01–20:14 | Speaker 1
stress test as well. And there it has got some failures, like 14 of 25 stress tests failed, and then it started to fix those bugs as well. And just scrolling

20:11–20:23 | Speaker 1
through, so if it finds a bug, it's marking it into the MD file, and then it'll fix [snorts] itself. And then once it is fixed, it'll check again to see if

20:20–20:34 | Speaker 1
it worked. So, finally, it does the same thing until all of it is passed. So, finally, it told me that all of it now passes. 25 of 25 behavior test passed,

20:32–20:44 | Speaker 1
and 12 of 12 smooth mood changes, and no layout problems at any size, which is what I want. So, here are some of the topics that we might cover later. For

20:42–20:53 | Speaker 1
example, the dark theme, and built features, and iPhone duo as well. iPhone duo is just an estimate because it's still developing. It It was just

20:50–21:04 | Speaker 1
recently launched, so I don't want to worry about it much. Now, it is asking me to open my phone, and then test the tilt feature. So, now, Claude actually

21:01–21:12 | Speaker 1
has completed its testing, and then it has done its part and fixed all the bugs. Now, it's actually my turn. So, I've got

21:09–21:22 | Speaker 1
the app in my phone in Xpogo. So, I would now basically use the app myself, and then see if I like it. So, this is a sign-up page. So, I'll click on plant my

21:20–21:33 | Speaker 1
seed, and it has got some sign-up options here. I'll say skip for now. I'll hit on Go, got it. Now, it is asking me to break the egg. I'll just

21:31–21:43 | Speaker 1
double-tap or triple-tap, and there you go. So, I've got the pet. It's got a cool animation here, and then I can give it a name for my pet. I'll leave it as

21:40–21:53 | Speaker 1
Pip. I'll call him he or him. Click on next. I'll pick the Pip's character. I would want it to be more curious, so I'll click on that. Next. And it's

21:50–22:03 | Speaker 1
asking for my name, so I'll click on Rakul. Next. So, it is asking me what does looking after yourself mean? So, I'll click on looking after my body, my

22:00–22:15 | Speaker 1
mind, and the people I love. Let's go together. And how many nudges do I need? So, I would say like two. And it is also got a quiet hours well,

22:12–22:25 | Speaker 1
which is good. And I would say moving more, sleeping better, eating well as well, and then being kinder to myself. So, I can only pick three. I'll click on

22:22–22:35 | Speaker 1
next. So, So asking how my energy is most days. I'll say up and down. Then when do I actually have a spare minute? So I would say mid days and evenings and

22:33–22:43 | Speaker 1
click on make my plan. Now it's actually making my plan and click on save. There you go. So it has got a plan for me. Got

22:41–22:55 | Speaker 1
morning task to do, drink a glass of water, eat something green. And then say one kind thing to yourself. And then I would say add a goal and I

22:52–23:05 | Speaker 1
would say to to gym. There you go. Looks good. And it has got a sign up page. I so I've not given my pricing yet, which is something that you would need to

23:02–23:13 | Speaker 1
decide later when you actually wanted your app to be published. So for now I'll just click on start my free 7 days. And here's a beautiful note for today.

23:12–23:23 | Speaker 1
It says you don't have to do everything today. Only one small thing counts. That's cool and I'll click on start my day. There you go. I really really like

23:20–23:34 | Speaker 1
this animation. It's pretty cool, smooth as well. Go on next. There you go. So it's Friday, 30th October and so it has got the tasks for today. So morning, the

23:32–23:45 | Speaker 1
first task is to drink water. So I'll drink the water. Go on tap. There you go. And then I just did one task so the Pip's energy has climbed to five points

23:43–23:55 | Speaker 1
and then I'll click on next. It's done to 10 and then just need one more task to complete. Go on next. There you go. So it's completed and Pip is full of

23:52–24:05 | Speaker 1
energy and I'll click on yeah and it says Pip grew a new leaf. That's great. And there you go. So I'm done for the day and I'm just scrolling through the

24:02–24:16 | Speaker 1
other screen. Need to calm. So I've got everyday goals is breathe. So it has got breathe in, breathe out, steady and quicker. It's pretty cool and got

24:14–24:24 | Speaker 1
reflect. So this is not yet built. Have I got the move version? No. So I'll have to build reflect move, focus and timer.

24:22–24:34 | Speaker 1
I'm going on to the next section which is Pip's garden. So I [clears throat] can basically select things that I can add to Pip's garden. Oh, that's that's

24:31–24:45 | Speaker 1
cool. So, I would need to own more drops for me to add more things to Pip's garden. So, for now, I can just add two. All good with that, and I've got

24:42–24:52 | Speaker 1
friends. I have an option to add friend. So, the feature is not built yet, but I can go ahead and build it. So, I think I

24:50–25:02 | Speaker 1
can basically add my friend and see their progress as well. And I can send kindness to them. It's great. I've got the you section, and it has got the days

25:00–25:11 | Speaker 1
that I showed up here. And then, it's got an option to back up, take a break, and nudges. So, I can basically set up nudges. And then, looks. So, look, it

25:09–25:20 | Speaker 1
only has um lighter version for now, which is fine. If you want calmer motion, I can select calmer motion, 10 plus, and help. That's great. So, this

25:18–25:30 | Speaker 1
is the app. It's pretty good. I didn't find any much of the bugs. It's just that few of the things that needs to be built. So, it just made me easy to sign

25:27–25:41 | Speaker 1
in by providing me a QR code. So, the app is built. Uh it's tested by Claude code as well as myself. Now, the next part is to build a launch

25:39–25:50 | Speaker 1
pack. Because you have the app, now you need to get the app assets if you want it to be published to App Store, yeah. So, the first thing that you would need

25:47–26:00 | Speaker 1
to do is basically find any videos that you like online. So, I found this in x.com, which is posted by someone. So, this is the video. So, I like this

25:57–26:09 | Speaker 1
video. So, what I did is basically just copy this, pasted the link in this prompt. You just need to provide some inspiration for Claude code on how it

26:07–26:18 | Speaker 1
needs to design it. So, I've asked it to make a launch pack for our app, a promo video for social media, and everything the App Store asks for. So, firstly, it

26:17–26:26 | Speaker 1
I've asked it to download the video and watch it moment by moment for it to understand the transitions, the motion graphics, and everything. So, while

26:24–26:35 | Speaker 1
you're testing, you can basically record the video yourself, or you can And ask Claude to do. So, if you've already got the recording, so you can just say that

26:33–26:44 | Speaker 1
you have the recording and it's in the folder. You just need to save it in your project folder. And I've asked it to go through all of them, and then I've

26:41–26:53 | Speaker 1
specifically said don't use AI image or any video generator. Use the same pet logo and name and colors and fonts as our design canvas in our app. For social

26:51–27:02 | Speaker 1
media, I've asked it to make promo video in two shapes. One is tall for Tik Tok, Reels, and Shorts, and then a wide one for Instagram and YouTube. I've asked it

27:00–27:10 | Speaker 1
to use real footage of our app. So, basically it needs to get a recording of the app, and then make any sound effects, basically. And before you

27:08–27:19 | Speaker 1
render the full video, save stills of the key moments and open them and check it yourself. So, I really wanted this to be done. And for App Store, check apps

27:18–27:29 | Speaker 1
current requirements yourself. So, I wanted the dimensions to be right. So, I've asked it to check by itself, make screenshots, and so on. And I've also

27:26–27:38 | Speaker 1
asked it to review Apple's app review guidelines, and make sure that nothing uses our original app's name or look for words. And if something needs

27:36–27:46 | Speaker 1
installing, just install it. Save everything in the folder called promo pack, this folder, with one folder for each social media, and one for App

27:44–27:55 | Speaker 1
Store. And once you're done, open the folder and then give a list of every file and what it is for. And I've asked it to don't post anything because I

27:53–28:03 | Speaker 1
wanted to review it myself and then upload it. That's it. While I was building this, I didn't record the app recording, so I've asked it to do the

28:01–28:13 | Speaker 1
recording by itself. And also, I've asked it to use royalty-free sounds and music because the sounds that Claude generates is not that good, so I just

28:11–28:22 | Speaker 1
wanted it use real sounds. That's it. And then started to build. Just need to wait for a few minutes, and there you go. So, we now have two videos. One is

28:20–28:30 | Speaker 1
the horizontal version, and then the other one is the portrait version. So, I'll now click on play. [music]

28:36–28:38 | Speaker 1
[music]

28:47–28:49 | Speaker 1
[music]

28:53–29:09 | Speaker 1
[music] >> And there you go. We got a vertical promo. Now, I would open the white promo as well. There you go. I'll just fast forward it and there you

29:06–29:18 | Speaker 1
go. So, it's pretty cool. Let me know what you think about this in comments below. And we have got the promo pack folder and we have got videos. This is a

29:16–29:29 | Speaker 1
video without any sound. This is with the sound. So, we've got like two videos that we can use. And then we have got a folder called App Store and it has got

29:26–29:39 | Speaker 1
the app icon, just this one, which we can basically upload it in the App Store. So, we have the preview that we can use, which will also go in our App

29:36–29:48 | Speaker 1
Store. It is actually designed to suit the App Store requirements. So, just fast forwarding it. So, it will give the user an idea of how the app would look

29:46–29:57 | Speaker 1
like before they install. It's pretty cool. And we have got the key moments here, which are basically the screenshots that you can add to the App

29:54–30:06 | Speaker 1
Store and App Store text as well. So, which is basically the text that you would paste inside the App Store when you are publishing the app. And it's got

30:04–30:15 | Speaker 1
a review check as well, which it did. Got the screenshots of how it would look like. It's pretty cool. So, these are the things that you can post in social

30:12–30:22 | Speaker 1
media as well as in the App Store, which is really great. It's like professional render. So, you don't need to really make any changes in here. So, it's

30:20–30:32 | Speaker 1
already ready to post kind of a thing. So, we have got like eight images, which is all you need for publishing your app in App Store. And that's it. So, we have

30:30–30:42 | Speaker 1
got the promo pack, which is built and it has given the requirements as well. And it has built the promos based on those requirements. And we have also got

30:40–30:52 | Speaker 1
the privacy page as well. So, this is the privacy policy. This is also one of the App Store requirements. So, it clearly states what then actually

30:49–31:01 | Speaker 1
stores, what then doesn't store, and all the motion graphics, and then the payments. So, it says this version doesn't take any payments, but if you

30:58–31:10 | Speaker 1
integrate Stripe or other payment gateways, you can ask CloudCode to basically change it. This is pretty cool. And this is the FAQs as well. So,

31:07–31:19 | Speaker 1
we have some common questions. How does it add or remove the goal? Everything. It's so cool. And we can update our support email here. So, that's it. So,

31:17–31:28 | Speaker 1
you have got the app, you have got all the promotion packs, all the privacy documents, FAQs, everything. So, let me know what you think of this build in the

31:26–31:36 | Speaker 1
comments below. Now, let's go into the next section. So, the app is built, tested, and ready to launch. Now, there are two things you can do with it. The

31:34–31:44 | Speaker 1
first one is building apps for small businesses. I would message local businesses like gyms, salons, clinics with a 30-second clip of your app. And

31:42–31:53 | Speaker 1
one of them is interested, get on a call with them, and then find out what eats up their time. Then build their version the same way. You just write the first

31:51–32:02 | Speaker 1
prompt around your notes from the call, and then give it a similar apps link if it's already there. The second one is putting your own app on App Store. Now,

32:00–32:11 | Speaker 1
that's your own, and you have your launch pack. For that, you need to join Apple's developer program, which is like 99 bucks a year. When it's ready, I like

32:08–32:17 | Speaker 1
to ask CloudCode to send it to App Store with export tools. To get downloads and reach, I would post promo video and the

32:15–32:26 | Speaker 1
pet animations as shorts on a social media account for the app. And you can even run Apple ads on the App Store. And to get paid, you can basically add a

32:24–32:35 | Speaker 1
subscription through Apple's in-app purchases. And a service called RevenueCat makes that a lot easier to set up. Payments don't work in Expo Go,

32:32–32:44 | Speaker 1
so ask CloudCode to to make a proper test build when you get there. Then you can also join Apple's small businesses program. So Apple takes like 15%instead

32:42–32:53 | Speaker 1
of a standard rate when you're making under $1 million a year. Either way, the hard part is done because you already have the app. So that's how you build an

32:51–33:01 | Speaker 1
animated app like Fringe with just Claude. You research it, you pick the pet, you pick the style, and then Claude actually builds the rest. Every prompt

33:00–33:09 | Speaker 1
from this video is in my free AI newsletter, so you can just go to that link, copy and paste them to your own Claude or chat today, and then build

33:08–33:18 | Speaker 1
amazing apps like this. If you think this is useful, hit that subscribe button. This is a new channel, and I really make content like these every

33:16–33:25 | Speaker 1
week which you can actually apply in your daily life. So let me know what you think in the comments below. I'll read all the comments and respond to those.

33:24–33:29 | Speaker 1
Until then, I'll see you on the next one. Happy building. Cheers.
