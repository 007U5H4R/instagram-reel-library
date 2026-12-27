# Transcript — Animated mobile invitation website with AI — Lovart visuals, one Claude Code prompt, how to sell it

<!-- provider: youtube-auto-captions en-orig; language: en-orig -->

00:00–00:09 | Speaker 1
This animated mobile website opens and reveals an elegant wedding invitation that you can send digitally to your guests. And I built the website with a

00:07–00:17 | Speaker 1
single AI prompt in Claude code, and it works for any occasion. Think of an invite for a Christmas dinner, or maybe for a kids birthday party, for example.

00:16–00:25 | Speaker 1
And it doesn't have to be something private. It works just as well for a venue that hosts corporate meetings, or for an invite to a business event.

00:23–00:31 | Speaker 1
Basically, anything where someone wants to send an invite that leaves an impression. [music] In this video, I show you three things.

00:29–00:39 | Speaker 1
First, to create the visuals with Love Art 2.0 to really make this website stand out. Then we build the whole thing with AI in a single prompt with Claude.

00:37–00:45 | Speaker 1
And in the last step, I show you how to market it and where to look for your first clients. And I want to briefly thank Love Art for sponsoring today's

00:44–00:52 | Speaker 1
video, and please stick around to the end because, as always, I prepared a small free gift for you as a thank you for watching.

00:52–01:00 | Speaker 1
So, the goal is to make an invitation website that feels personal and unique, and it should give that extra flair to an event. So, to give it that handmade

00:59–01:08 | Speaker 1
look and feel, I want the invitations to feel like real paper cards, but redesigned. Like a classic invite, but better. And then, to amplify the

01:06–01:16 | Speaker 1
handmade feel, I used these watercolor drawings. To make these visuals, we use Love Art. And Love Art is a platform where you can access all the newest AI

01:14–01:24 | Speaker 1
image and video models in one place. And what makes it unique is that it combines an infinite canvas with their own AI agent. With Love Art open, you can

01:22–01:32 | Speaker 1
either select an image model and start prompting, or what I did instead is use their new AI agent, Artie. Artie is basically a smarter design agent. It

01:30–01:39 | Speaker 1
first asks some questions about your preferences. It remembers what you like and improves over time. And it can even schedule tasks and check your canvas for

01:38–01:47 | Speaker 1
consistency, which is perfect for today's use case where I need a whole set of visuals in a consistent style. So, I open a new chat, and I give it

01:45–01:54 | Speaker 1
specific instructions for this task. I tell it to create images for an elegant wedding theme, and that I need two different types of assets. First, the

01:52–02:02 | Speaker 1
illustrations, which are the hand-drawn watercolor images on a plain white background, and second, those classic embossed paper cards. And I mentioned

02:00–02:08 | Speaker 1
that I don't want any text because I'll add the text later when I turn it into a website. >> [music] >> And I end the prompt with the model

02:06–02:16 | Speaker 1
settings because I want the newest GPT image 2.5 for the images and Cidens 2.5 for the videos for the best quality output. And I already knew what I

02:15–02:23 | Speaker 1
wanted, but if you are not sure how to start your project, you can also ask the agent to research wedding design trends,

02:21–02:31 | Speaker 1
for example, and let it come up with a style for you. And these are the results it created. Exactly what I was looking for and really consistent, too. And what

02:29–02:39 | Speaker 1
I really like about working with an AI agent like this is that I can now simply ask it to create similar visuals for, let's say, a 2-year-old's birthday, for

02:36–02:47 | Speaker 1
example, and that's enough to get a whole new set of images all in a similar style. Once the images are ready, I move on to the opening video. And this is the

02:45–02:54 | Speaker 1
most important part of the website because it is the first thing that someone sees when they open the link. So, I select two of the images we just

02:52–03:02 | Speaker 1
generated on the canvas, one as the start frame and one as the end frame. And I asked for a 5-second video where the card opens like a door and then

03:00–03:11 | Speaker 1
reveals the card from the second image. I prompted for a 9x16 ratio, and I specifically wanted that vertical ratio because the video needs to fill the

03:08–03:18 | Speaker 1
entire screen of a phone. In the first result, the start frame didn't cover the entire screen, which looked a bit awkward. So, I gave it another try, and

03:16–03:26 | Speaker 1
I explained what went wrong to the AI agent. And as I mentioned, this is the most important part, and if it doesn't look good, the entire experience is not

03:23–03:28 | Speaker 1
good. But then, the second time around, it looked perfect.

03:34–03:43 | Speaker 1
Now that all the visuals are ready, the next step is to build the website. And this part is actually more simple than you might think. I use Cloud Code for

03:41–03:51 | Speaker 1
this, and I first create a project folder on my computer with a second folder inside it called visuals. Here I store the images and the video

03:49–03:59 | Speaker 1
that we just generated. And then, in Cloud Code, I select that folder and then I paste in my prompt. I usually recommend adding a reference

03:57–04:06 | Speaker 1
image so that Claude can see how you envision the website, but with a prompt this detailed, it is not a requirement. So, let me quickly walk you through the

04:04–04:14 | Speaker 1
most important parts of the prompt here. I start with the goal, a save the date website that feels like a printed invitation, and then I point it to the

04:12–04:21 | Speaker 1
visuals folder and Claude matches every file to its spot by itself. I also ask it to clean up the white backgrounds of the images with the

04:19–04:29 | Speaker 1
watercolor drawings by using a multiply blend mode. Next comes the layout from top to bottom. The hero is one phone screen

04:26–04:35 | Speaker 1
tall. The video plays once, stops on the open card, and then the names, the date, and the image fade in. And because every

04:33–04:41 | Speaker 1
phone has a different screen size, I ask it to position the text relative to the video, so it always lands exactly inside

04:40–04:50 | Speaker 1
the card. And below that come the personal note, then the scrollable timeline of the day. Next comes the location, and finally the dress code and

04:48–04:57 | Speaker 1
the signature of the couple. For the fonts, I use Cormorant with tangerine for the signature, and for the animations, the feeling that I'm going

04:55–05:05 | Speaker 1
for is slow and soft, so nothing bounces and everything fades in gently as you scroll. And my favorite part is the timeline. The line draws itself as you

05:02–05:12 | Speaker 1
scroll, and every time it reaches a moment of the day, the icon and the time slide in, and this works perfect on a mobile, in my opinion. And in terms of

05:10–05:19 | Speaker 1
sharing the website with clients, you can use a free hosting service like Cloudflare, for example, and then connect it directly inside Claude. And

05:18–05:28 | Speaker 1
you really only need one single domain with a custom URL that your client can share with whoever they want. So, no need for setting up a back end or

05:25–05:35 | Speaker 1
anything. So, the website is done. Now, let's go over how to market it and where to look for clients. And I think that there are

05:33–05:43 | Speaker 1
two interesting ways to sell this product. The first is to contact people and businesses who are already in touch with your target audience. Think of

05:41–05:52 | Speaker 1
venues that host meetings, wedding planners, and event photographers, and then offer them all the same deal. They offer your invite websites to their

05:49–05:58 | Speaker 1
clients and you split the revenue. And they have every reason to take this deal and sell it for you. It is not just a great addition that they can add to the

05:57–06:06 | Speaker 1
experience that they were already selling, but they also earn a cut whilst their clients don't have to pay more whenever they need more invites because

06:04–06:12 | Speaker 1
everything is digital. And the second option is to sell this as a digital product on an online marketplace like Etsy. And Etsy has a

06:11–06:21 | Speaker 1
large and popular digital product section, so it's a great fit by default. And I sell digital products like website themes myself on Etsy. And besides these

06:20–06:29 | Speaker 1
invitation websites, you could easily upsell here and offer things like photo books and social media templates, which work all great in my experience. The

06:28–06:37 | Speaker 1
most important thing when you sell on Etsy is improving what your product looks like by using good looking mockups. And this is something that we

06:34–06:45 | Speaker 1
can also use Love AI for. We can just continue in the same chat and tell RT, the AI agent, that we need a photo-realistic iPhone mockup that

06:43–06:53 | Speaker 1
matches the rest of the images. And you can see it right away creates images that uses the same elements as before, like the wax seal, the embossed paper,

06:51–07:01 | Speaker 1
and the small olive branches, but now in a photo-realistic setting. To place your own design on the phone, you can either use an editing tool like

06:58–07:08 | Speaker 1
Photoshop or ask Love AI to do it for you. And it masks your website to match the phone screen perfectly. And you can even take it a step further and ask it

07:06–07:16 | Speaker 1
to animate the mockup so it scrolls through the website on the phone. And that's everything you need to know to create a beautiful animated

07:13–07:22 | Speaker 1
invitation website with AI. [music] I hope you enjoyed this video and I would love to hear your thoughts about this concept. So, let me know in the

07:20–07:29 | Speaker 1
comments. And if you'd like to see more designs that are built with AI, then please subscribe to my channel. And also, I added all the prompts that I

07:27–07:37 | Speaker 1
used and all the visuals from this build as a free download in the description, so you can use them in your next project. Thank you for watching and I

07:34–07:39 | Speaker 1
hope to see you in the next one. >> [music]

07:45–07:47 | Speaker 1
>> Hey.
