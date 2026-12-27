# Transcript — This Free Repo Lets Claude Code Build Any Mac App

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:08 | Speaker 1
I built this app in an afternoon and it replaces 10 apps that I was using on my MacBook. And here's another app that I built today. It's a clone of my favorite

00:07–00:16 | Speaker 1
to-do app with all the features that I like and nothing else, completely private. And even this video that you are watching right now is completely

00:14–00:24 | Speaker 1
recorded, edited, and exported in a custom app that I made for my Mac. And I built all of these apps just using Claude code. They're native macOS

00:22–00:32 | Speaker 1
applications written in Swift. They are optimized to run on my Mac, my data stays private, and when I want a new feature, I just open Claude and ask for

00:30–00:40 | Speaker 1
it. So, a few weeks ago, a repository called reverse engineer anything blew up on GitHub. And most people started testing it on tools from Adobe or video

00:38–00:47 | Speaker 1
games. And now the reverse engineer anything repository is great when you really want to understand how something is built. But when you convert that into

00:45–00:54 | Speaker 1
an application that you are using, you quite quickly run into issues that it doesn't look good, it might not work on your operating system, and it's just not

00:53–01:00 | Speaker 1
what you're looking for. But I wanted to take this a step further and really see how far I could push this and whether I

00:58–01:08 | Speaker 1
could literally replace all of the apps that I was using and paying for on a daily basis with this exact approach. And as you can tell from the intro, it

01:06–01:17 | Speaker 1
worked. So, I turned my entire process for building highly performant macOS native applications into a series of skills that I'm going to share with you

01:14–01:25 | Speaker 1
for free in this video so you can build anything that you want on your Mac. And I call it Bama, build any Mac app. And now this repository doesn't replace the

01:23–01:33 | Speaker 1
reverse engineer anything repository, but it's rather an extension of it. With REA, you can figure out how something is built, and with Bama, you can turn this

01:31–01:41 | Speaker 1
into a beautiful, optimized native macOS application. So, let's quickly go over how this repository works and then I'll show you how you can build with this. It

01:39–01:49 | Speaker 1
is simply a collection of skills, and they are grouped into the following categories. We got start, we got planning, we got coding, we got design,

01:47–01:58 | Speaker 1
and we got shipping. And I've really bundled everything that I know as an engineer about building great products into this, and I paid special attention

01:56–02:07 | Speaker 1
to user experience and design, which is still an area that a lot of these AI coding agents struggle with. And what I've done is I've simply packaged these

02:04–02:16 | Speaker 1
skills as a plugin for you to install in Claude. So, you can just point your Claude at this repository and it will do it for you or you can do it manually by

02:14–02:24 | Speaker 1
running the commands over here and simply pasting it into a session. Now, I will show you how to do this with Claude, but if you want to use any other

02:22–02:32 | Speaker 1
coding harness, you can of course do so in instructions are in the repository. So, you can run the {slash} Bama command in Claude, but you don't really even

02:30–02:38 | Speaker 1
have to mention that because if you have the skill in the plugins installed, if you just mention anything about building

02:36–02:45 | Speaker 1
a macOS application, Claude will automatically start to use these skills. And then after the installation, the best place to get started is by looking

02:44–02:53 | Speaker 1
into the specs. Here are all the features that I built inside the utility tool that I am using right here. So, I can snap the windows, make it bigger,

02:51–03:00 | Speaker 1
but there's also clipboard history in here, a color picker. So, let's say you want to build the window snapper. What you can do is you can simply just

02:58–03:07 | Speaker 1
copy-paste this example over here and then you can just paste that URL into a new Claude session and ask something like, "Can you build me a macOS

03:05–03:15 | Speaker 1
application based on this spec below? I want to build a window snapper. Make sure to use the Bama skill." See that speech bubble? That is a Glido, the

03:13–03:23 | Speaker 1
world's best dictation tool for developers. It's private by design, lightning fast, and no electron app eating up your RAM. It's also the only

03:21–03:30 | Speaker 1
dictation tool that lets you send tasks straight to Claude and Code X. And unless you have an H100, this is not an app you can simply rebuild. So, grab the

03:28–03:38 | Speaker 1
link in the description. You can get a free month of pro so you can try out all the features with unlimited use. And I can guarantee you you will like this app

03:36–03:48 | Speaker 1
better than whatever tool you are using right now. And Claude will then go to work and start with the main Bama skill, which is

03:46–03:56 | Speaker 1
the map of what the agent needs to do in order to build the entire application. So, you can see that the whole process is here all the way from ideation to

03:54–04:04 | Speaker 1
research to improving an application. And it's got all the steps that you need, even creating a beautiful app icon that you can use for your app. So, we

04:02–04:11 | Speaker 1
start with planning, building, designing, and this is the magic to it that lets Claude be able to handle this all on its own. And then once you have

04:09–04:20 | Speaker 1
the foundation of an application, which usually takes a couple of minutes, you can just add more and more to it. That's exactly what I did with Onyx. I started

04:18–04:27 | Speaker 1
with the windows, then I added the switcher, then the launcher. And when I want something else added to this app, I simply come over to Claude and ask

04:25–04:36 | Speaker 1
something like, "Hey, can you add a beautiful home screen to Onyx, this application, to give like an overview of how we are using this app?" And you'll

04:34–04:44 | Speaker 1
find that building with this will give you so much better and higher quality outputs of applications because all of the decisions that are already made for

04:42–04:52 | Speaker 1
you. All right, and there you can see we now have this home screen where we see an overview of all of the features that we have in here. We can see our rhythm.

04:50–05:00 | Speaker 1
This is super cool, right? So, when now we can just use the app. And even what I included in here is just a whole bunch of different teams that you can pick

04:57–05:07 | Speaker 1
from. So, this is really what I like about building something that is truly for you. I have the creator mode in here. I can record. I can take

05:05–05:13 | Speaker 1
screenshots. I have the launcher. Now I also have this home screen in here. And now the full specs for that app are also

05:11–05:20 | Speaker 1
in this repository. So, you can clone it, copy it, and change it however you like. And now building your own apps is cool, right? But should you really do

05:18–05:28 | Speaker 1
this? Is this a good idea? And I would say absolutely yes. And I think in the future more and more people will realize that this is actually now possible. You

05:26–05:35 | Speaker 1
own your own data, so you don't have to share it with people, no accounts, you don't have to pay for it, no billing. And if you look around you right now,

05:34–05:44 | Speaker 1
what is going on in the tech industry and with applications and websites as a whole, we got supply chain attacks. Like more and more companies are getting

05:41–05:53 | Speaker 1
hacked all because of AI. And why would you pay a subscription and share your data with some company just to manage your to-do list, right? That is now all

05:51–06:00 | Speaker 1
possible by building a simple application natively on your Mac. And now, here are some tips to get the absolute most out of this. So, in the

05:58–06:09 | Speaker 1
repositories, there is a set of basic skills that if you ask a basic question like build me a to-do list app, then it will build it for you. But, you can go

06:07–06:18 | Speaker 1
really deep on design. So, if you have a very particular look and feel that you want to replicate or create, there are design skills in here. There is even a

06:17–06:26 | Speaker 1
feature in there that allows you to screenshot applications that you like, and via Claude Code computer use, it will go through that application or

06:24–06:34 | Speaker 1
website. It will take screenshots on all of the pages, and then it will create a design system, which is the look and feel of how buttons, fonts, and colors,

06:32–06:42 | Speaker 1
and all the UI in an application, what that looks like, and it will put it into a design system for you to use. Now, if you want to build highly performant

06:41–06:49 | Speaker 1
applications, let's say you're working with video, with audio, or anything that really takes a toll on the GPU, there is

06:47–06:58 | Speaker 1
a skill in there to really optimize the performance of your application. And there is a scientific process and loop in there that specifically instructs

06:55–07:06 | Speaker 1
Claude how to do this, how to measure, and then improve. Using that process alone, I've been able to cut the export time in my video editor by literally 10

07:04–07:12 | Speaker 1
times. And now, there's also a skill in there to improve your code base architecture over time. Because as you start with a small idea and a simple

07:11–07:20 | Speaker 1
application, and you start to add more and more and more code to it, usually your code base gets messy, and you want to apply what's known as refactoring.

07:19–07:28 | Speaker 1
So, this repository will also automatically do that for you, applying all of these software engineering best practices in order to create solid

07:26–07:36 | Speaker 1
applications. And now, then finally, one cool thing that you can try out is the agent CLI. So, I've set this up in such a way where if you build an application

07:34–07:45 | Speaker 1
and you want your agents to drive that app, for example, let Claude Code manage the mail app that you create, or the to-do app that you create. There is an

07:43–07:54 | Speaker 1
agency I skill that builds the application, but then underneath builds a CLI for that, so that your agent can also natively interact with it. So, you

07:52–08:02 | Speaker 1
can not only build cool tools that you like to use, but also let your agents use it. All right, and that's it for this one. All the links are down here in

08:00–08:09 | Speaker 1
the repository. Make sure to check it out, and let me know down in the comments what you are going to build with this. And if you like it, make sure

08:06–08:13 | Speaker 1
to also give it a star on GitHub. All right, and then I hope to see you in the next one.
