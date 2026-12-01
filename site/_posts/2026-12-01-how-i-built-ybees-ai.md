---
title: "How I Built YBees.ai: Turning YouTube Chat into a Map of the Conversation"
date: 2026-12-01 12:00:00 +0200
categories: [AI, Product]
description: "The product decisions behind YBees.ai: turning a fast-moving YouTube conversation into topic clusters, sentiment shifts, and evidence you can inspect."
---

A busy YouTube chat is easy to mistake for a wall of text. Messages arrive faster than one person can read them, and the loudest comment can make a whole audience look like it agrees.

I wanted YBees to help answer a more useful set of questions: What is this audience talking about? Where do people agree or disagree? And how is the conversation changing over time?

## A score needs a subject

A single sentiment score is a start, but it leaves out the thing that matters most: what people are reacting to. “The chat is 60% positive” doesn’t tell you whether viewers support one person and criticize another, or whether the room is split down the middle.

So I built the analysis around topics and entities. YBees groups messages around the people and subjects being discussed, then labels the reaction as supportive, critical, or neutral. That makes it possible to look at the mood around a particular topic rather than flatten the whole stream into one number.

## Clusters show the shape of a debate

The cluster view came from another question: which topics and people are being discussed together, and where do the camps form?

In one Tousi TV analysis, the audience was almost evenly split: 1,563 commenters were supportive and 1,596 critical. The more interesting signal was the structure around that split. The IRGC drew far more critical than supportive reactions, while the U.S., Israel, and Donald Trump sat on the supportive side. One contested center, with clearer groups around it.

A separate Al Jazeera analysis showed another pattern. The U.S., Israel, Trump, and Ukraine appeared tightly connected in the most-attacked cluster; Palestine was the most-supported topic; Iran, Russia, and India fell into a more polarized area where the picture was less clear.

That’s why I wanted the visualization to show relationships, not just rank topics in a list. A cluster can reveal whether the chat has two clear camps, one contested center, or a more complicated mix.

## Time changes the story

The same topic can move quickly as events unfold. In a seven-day Vibe Explorer view around Mikhail Sheitelman’s channel, Zelensky’s rating reached 62%, up 26.3 points, while Trump’s was 10%, down 25.7 points. The post described the channel’s audience rallying around Zelensky as Trump criticized him.

That kind of view is useful because it makes change visible: not just which topics are present, but how the audience’s reaction moved over a selected period.

## Keep the evidence close

A chart should be a doorway into the conversation, not a substitute for it. When a trend or cluster catches your attention, you should be able to inspect the messages behind it and decide whether the summary fits what people actually said.

There’s also an important limit: these are measurements of a particular channel’s commenters over a particular time window. They aren’t polls of all Ukrainians, Iranians, or anyone else. YBees is meant to help understand the audience in front of you, not claim to speak for a whole country.

That constraint shaped the product as much as the visualizations. The goal isn’t to produce a confident-looking percentage and stop there. It’s to make a fast-moving discussion easier to explore, question, and understand.

That’s the version of YBees I wanted to build: a way to see the conversation take shape, follow how it changes, and still get back to the voices that produced the signal.

[Explore YBees.ai](https://ybees.ai/) · [More examples from YBeesAI on X](https://x.com/YBeesAI).
