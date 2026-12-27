# Transcript — This one trick makes Claude disgustingly good at app design

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:12 | Speaker 1
This is what Claude designs when I ask it for an invite for inflow. And this is what Claude designs when I add 620,000 different UI screens from

00:09–00:22 | Speaker 1
companies like Strava, Headspace, and Uber via the Mobbin MCP server. It's the same prompt, the same ask, wildly different results. If you've ever

00:20–00:31 | Speaker 1
built anything with AI, you know it generally spits out the same stuff, the same colors, [music] gradients, fonts, shadows. It all looks

00:28–00:39 | Speaker 1
the same and it's all AI slop. Well, in this video, we're going to dive into how to get better design outcomes when you give Claude really great design

00:36–00:49 | Speaker 1
references to design and build from. So by the end of this video, you can take these learnings away and immediately go apply them to your app today. And this

00:46–01:00 | Speaker 1
one is going to be much more of a deep dive, raw. I'm going to walk you through everything, the setup, the prompting, the connections, what outputs look like.

00:58–01:09 | Speaker 1
So grab a cup of coffee and let's dive in. What we need to do before anything else is define what we're building and the

01:06–01:19 | Speaker 1
why behind it, the requirements, and everything that goes into building a product or a flow or a design, right? So traditionally, a project manager will

01:17–01:26 | Speaker 1
create what they call a project requirements document or a PRD. And that's where it basically outlines everything that you need to know about

01:24–01:34 | Speaker 1
the requirements, what to build, what features to build, who you're targeting, what success looks like, and all of the things surrounding what you

01:32–01:43 | Speaker 1
traditionally would get from your team members. And so we're going to go in and we're going to have Claude create that. You don't have to do that necessarily.

01:40–01:51 | Speaker 1
You could be a little bit more brief, but I think to get the best outcomes, if you tell Claude you want a project requirements document created because

01:49–01:59 | Speaker 1
we'll be creating an app, it gives it better and better context to be able to then execute even further on a great outcome. So now let's start drafting

01:58–02:08 | Speaker 1
this. So I'm going to just talk to Claude and we're going to tell it. Hey Claude, I am building a fitness app and I want to create a project requirements

02:07–02:17 | Speaker 1
document [music] that outlines everything we need to know to be able to effectively build this and design it. And so, create that project

02:16–02:28 | Speaker 1
requirements document [music] and then keep in mind that we'll probably be going flow by flow to create this. So, create that and then we will check back

02:26–02:37 | Speaker 1
in. So, I'm going to go ahead and generate that and then we'll check back in when everything is ready to go. Okay, so now

02:35–02:45 | Speaker 1
we've had it created the PRD document and it took about 5 minutes to create, but now we can kind of see the whole breadth of what it's explaining,

02:44–02:53 | Speaker 1
what the loops are. It's telling a product overview, a bunch of decisions around it, the goals and the success metrics, who we're trying to target,

02:52–03:03 | Speaker 1
scope, and then flows, flow specs, all that kind of stuff. You could be very specific with telling it exactly what you want on front and I would suggest

03:01–03:10 | Speaker 1
that, but for us we're just doing it like bare bones like okay, do the PRD document for us as if we don't really know yet. We're exploring and we're

03:08–03:16 | Speaker 1
trying to just really say like help guide us through this experience because I think a lot of people that will be watching this video that is what they're

03:15–03:24 | Speaker 1
going to be doing. They're like hey, I just know I want to make a workout tracking app. [music] Help me make the best and get the best outcomes that I

03:22–03:33 | Speaker 1
possibly can. So, it created this for us. Now we want to take this over, give it to Claude and say hey, generate us a flow.

03:31–03:43 | Speaker 1
Okay, so now let's talk to Claude and have it generated. Hey Claude, I want you to ingest, read through the entire project requirements

03:39–03:56 | Speaker 1
document that you have created and then I want you to create me a flow for inviting a friend to the app. Make sure you generate it in Figma

03:51–04:07 | Speaker 1
and you use auto layout and frames. Then check back with me. So, we're going to do that. We're going to give it the Figma link to

04:04–04:15 | Speaker 1
create the thing in, [music] and then we are going to let it cook. So we'll check back in once it's generated all that in the Figma file,

04:14–04:24 | Speaker 1
and then we'll be able to continue from there. Okay, so it's back and it's generated our invite flow. There's nothing bad

04:21–04:32 | Speaker 1
necessarily about this, um except that it looks like every other AI generated app out there. It is exactly what I was expecting, right? So

04:30–04:42 | Speaker 1
it's got the, you know, single color gradient. It's got the placeholder lighter colored stuff behind it. You know, it's got the just generic AI

04:40–04:49 | Speaker 1
slop feeling. It's not as bad as some of them, but it is this sloppy kind of just like, ah, I've seen it a bunch of times

04:47–04:59 | Speaker 1
and it feels AI generated, even though it has kind of the core features and functionality that we need. And so now let's see the results when we prompt

04:56–05:09 | Speaker 1
basically the same thing and [music] we also go and connect the Mobbin MCP, which is the sponsor of today's video. Mobbin is a website that allows you to

05:07–05:19 | Speaker 1
go look through inspiration from mobile apps, websites, animations from thousands and thousands and thousands of real shipped products to get inspiration

05:17–05:29 | Speaker 1
for your own product and be able to elevate it to the next level. Okay, so now just to show that we are [music] starting from scratch, we have a

05:27–05:39 | Speaker 1
brand new chat window and we are going to paste [music] the exact same prompt that we did from the last one in here. We are going to remove

05:37–05:47 | Speaker 1
the old Figma [music] link cuz we're going to have our generated in a brand new Figma link because we want to make sure that it is

05:44–05:59 | Speaker 1
it is as raw and doesn't sample anything else as possible. And then the one thing that we want to make sure we have is we want to

05:56–06:25 | Speaker 1
make sure we say connect to the Mobbin MCP reference uh other apps invite flows to get a better understanding of the experience

06:25–06:51 | Speaker 1
you should be building. But when you generates the designs in Figma [music] reference only one and this I cannot stress enough if you

06:49–07:09 | Speaker 1
want good outputs tell it to reference [music] one design style not multiple. So this will this one line here will cause you

07:06–07:21 | Speaker 1
so much less headache when it comes to getting outstanding design outcomes when you leverage [music] AI MCP connections, anything like that it

07:19–07:32 | Speaker 1
is like paramount. You can think about this as you're giving direction to a junior or a rookie or somebody that's brand new in

07:29–07:39 | Speaker 1
the space and they need that guidance because if you give somebody 15 different design references and say make something like these 15 it's so hard to

07:38–07:47 | Speaker 1
understand, but if you say make something that's like this it's way easier for somebody to catch on and [music] understand the concept. So

07:45–07:55 | Speaker 1
AI is no different than that and so just make sure you include that when you [music] are prompting. So now we're going to go connect

07:53–08:04 | Speaker 1
the MCP. Okay, so if we go into our connections [music] in our settings and we go down to customize and then we see Mobbin down

08:03–08:11 | Speaker 1
here if you don't have it search for it up here for Mobbin. But we're going to go ahead and connect that. It's going to then route us over

08:10–08:19 | Speaker 1
to connect it. We'll continue connecting. You'll have to have a paid version for this, but link [music] in the description if you

08:16–08:30 | Speaker 1
want 20% off of your plan. Uh you can go ahead and join there and check it out. Uh but it is very very helpful. So we'll connect that and then [music]

08:28–08:41 | Speaker 1
boom, we're now connected. And so now let's move over to back to our chat window and let's finish up this uh piece to see what kind of output we're

08:38–08:51 | Speaker 1
going to get from this. So so now we can see as it's going over here, it's pulling in these references, right? So it's crawling through

08:49–09:05 | Speaker 1
and it's pulling in real mobile app references. It's pulling in a flow for Havy, for Health Mate, Future Pro, Fitbit. And it's going in

09:04–09:13 | Speaker 1
and pulling all these real references [music] that it can go and see so that it understands how real apps are doing it. And it does

09:12–09:21 | Speaker 1
it for a ton of them, [music] right? Invite a friend in general. Sometimes it's for a fitness app. Sometimes it's just general invite a friend links.

09:19–09:31 | Speaker 1
And it's able to pull those across all of its thousands and thousands of apps. And I use this on the daily because it's basically just like references from

09:29–09:39 | Speaker 1
world-class designers and teams that have spent millions of dollars to actually get to the point where they've shipped these things. And so there's

09:37–09:51 | Speaker 1
a bunch of research. It's not just out of the blue, nothing behind it. And so there's a lot of proven patterns and styles and things in this, which is what

09:47–10:02 | Speaker 1
makes this so effective and powerful. Okay, so Claude worked for about 10 15 minutes, but now we have the invite a friend flow, [clears throat] which is

09:59–10:12 | Speaker 1
significantly cleaner and better than what we had in the last one, right? So there's stuff we can do to make it even better, but this is extremely better of

10:09–10:24 | Speaker 1
output for a single prompt and a single connector update, right? So it does the flow of inviting a friend, adding a message to invite that friend

10:21–10:35 | Speaker 1
so the message that your friend sees is custom so it doesn't feel like a spammy invite which is a nice nod to trust. It then has a nice QR code,

10:33–10:45 | Speaker 1
the share sheet, invite sent bringing in the toast, who you invited, what their process is or where they're at within the invite and

10:43–10:55 | Speaker 1
the accepting of the invite flow, and then a little bit of a notification when that person has joined. And so this looks significantly better than if

10:52–11:04 | Speaker 1
we go over here to this, right? Very much not AI slop versus AI slop. [music] And one thing that I will show you real quick also is

11:02–11:14 | Speaker 1
the way that we make this feel even more polished very very simply if we were to use ChatGPT this would have probably done this for us but because we use

11:10–11:23 | Speaker 1
Claude as our AI connector with Mobbin uh it can't generate images but watch I will go real quickly and I will add in real profile pictures across this

11:20–11:31 | Speaker 1
experience rather than just initials and you'll see how much more polished that feels uh for bringing this to life to feel

11:28–11:40 | Speaker 1
even less like it was generated by AI. And [music] so let's go put that in and then we will check back in just one sec. Okay, so we're back and we've generated

11:37–11:48 | Speaker 1
it and we've added the profile images in, right? And so you can tell significantly like how just adding in some profile images

11:46–11:57 | Speaker 1
and some pictures makes a huge difference in just the quality and the polish level. So that shows you some of the impact that these MCP

11:54–12:06 | Speaker 1
connectors and like detailing out what your design should be, having it reference one image and just being very specific with these pieces. So

12:05–12:19 | Speaker 1
yeah, I just kind of wanted to give a full walkthrough of a real use case of how this makes a huge on the design output. So your outcomes will

12:17–12:28 | Speaker 1
vary, but if there's two things you can take away from this entire video, it is number one to connect the mob in MCP server so that your agent has the

12:26–12:38 | Speaker 1
ability to reference thousands and thousands and thousands of shipped products so it can understand the why behind the designs that you're creating. And number

12:36–12:49 | Speaker 1
two, tell it to reference only one design style, not multiple, so that it executes better and doesn't drift. If you made it to the end of the video,

12:46–12:54 | Speaker 1
I appreciate you so much for being here. Drop in the comments what you'd like to see me cover in the next video. Hit the

12:52–12:57 | Speaker 1
like and subscribe button and we'll see you next time.
