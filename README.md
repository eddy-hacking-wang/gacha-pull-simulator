# Gacha Pull Simulator

I created this project using Python and WITHOUT the use of AI.

## An Introduction to Gacha Games

Gacha games are a type of game popular in East Asian countries, and they are called that because powerful units are obtained through random chance pulls, like those mystery boxes that you get at the store with a rare chance of containing a valuable item. Some popular gacha games include Genshin Impact and Honkai Star Rail.

Every gacha game involves some sort of core gameplay. This can be in the form of a turn-based battle system such as Honkai Star Rail, an open-world fighting-based RPG such as Genshin Impact, or more enclosed, fast-paced fighting. The core gameplay does not have to be fighting. It can be based in cards, racing, or anything, really.

The main constraint on the gameplay is that it should be oriented around valuable units which are obtained through random chance. In most gacha games, these units are characters and the weapons they use, but they don't have to be - they can be cars if you wanted to make a gacha game centered around cars. Unlocking more powerful units makes you more effective at playing the game, though oftentimes units are also designed to be appealing.

I will take as an example Honkai Star Rail. As mentioned previously, it is turn-based combat. Your team consists of four characters that each have their own unique moves and benefits. You unlock these characters through the gacha system and then mix-and-match them together. In addition, each of these characters should equip a weapon, referred to in the game as a "light cone." These light cones are unlocked through the gacha system, too.

Every obtainable item that you can get in Honkai Star Rail, such as characters, light cones, food, equippables, etc, are given a rarity, ranging from one star to five stars, with one star being the most common and five star being the rarest.

In Honkai Star Rail, all characters are either four star or five star, and all light cones are three star, four star, or five star. The "premier" items that people actually want and will likely spend money to obtain are the five star items. The four star and three star items are relatively easy to get.

Let me familiarize you with the pulling system in gacha games. As you play the gacha games (or if you spend money), you unlock pulls (which can be called different things in different games), kind of like a ticket that allows you to spin a wheel. So, what are the "wheels?" The "wheels" that you spend pulls on are called "banners." Each banner has at least one featured five-star that everybody tries to pull for.

The first banner that you come across in a gacha game is the "standard banner." This banner is available at all times and features a few five star characters and light cones. This standard pool never changes, and in the lingo they are called "standard five-stars."

Say you spend a pull. In Honkai Star Rail at least (this will vary depending on the game you play), you have a 5.1% chance to get a four-star or above, and a 0.6% chance to get a five-star or above. This is not where it ends, though.

Every time you spend a pull, the game keeps track of how many pulls you've spent in two counters: a four-star counter and a five-star counter. Every pull where you do not pull a four-star or above, the four-star counter increments by 1. Every pull where you do not pull a five-star, the five-star counter increments by 1.

Now, if the four-star counter ever reaches 9, the next pull is guaranteed to be a four-star or above (99.4% for a four-star, 0.6% for a five-star). If the five-star counter ever reaches 89, the next pull is guaranteed to be a five-star. This makes it so that you are guaranteed to get a four-star within 10 pulls and a five-star within 90. Every time you pull a four-star, the four-star counter resets to 0. Every time you pull a five-star, BOTH the four-star AND the five-star counter reset to 0. 

If you pull a four-star, it will select one of all existing four-star items to give you. If you pull a five-star, it will select at random one of the featured five-stars to give you. Since we are talking about the standard banner, you will get one of the standard five-stars, at random.

Now that we are done talking about the standard banner, let us talk about limited banners. Gacha games are live-service games, meaning that they continue to create new characters and light cones over time and release them sequentially. These are called "limited" characters and light cones, and are the things that people really, really want, because they are the best units in the game. Needless to say, all limited items are five-stars, and generally limited banners have only one featured item that will be given when you pull a five star. (and also, in most gacha games, note that the pulls that you use for standard banners are different from those that are used for limited banners)

For limited banners, note that they are separated into character banners and light cone banners, whereas for standard banners they were merged into one.

The pulling system for limited banners follows the pulling system for the standard banners listed above, with the same numbers for the four-star and five-star counters. However, there is one extra system called the fifty-fifty for characters, or the seventy-five-twenty-five for light cones.

When you pull a five-star on a limited character banner, there is a fifty percent chance that the banner will give you the featured limited character, and there is a fifty percent chance that the banner will give you a standard five-star mentioned above, but only a character. If you are given one of the standards, this is often called "losing the fifty-fifty." 

Light cone banners have a similar system, except the chance of getting the featured is seventy-five percent and the chance of getting a standard is twenty-five percent and the standard five-star is always a light cone. So getting the standard is called "losing the seventy-five-twenty-five." In addition, the five-star threshold is 79 instead of 89, meaning that you are guaranteed a five-star within 80 pulls, not 90.

However, Honkai Star Rail is not (that) ruthless. If you lose the fifty-fifty on a character banner once, the next time you pull a five-star, you are guaranteed the limited character. The same goes for the seventy-five-twenty-five, except for light cones. You cannot use the fact that you lost a seventy-five-twenty-five on a light cone banner to guarantee a limited character, though, and vice versa.

There are some other terms commonly used in gacha games. If you do not get a five-star until the 90th pull for a character, 80th pull for a light cone, this is called "reaching hard pity." If there is hard pity, there is also soft pity, which varies from game to game and it is often not confirmed how soft pity works.

There are some other technicalities that you should know about that I will not dwell on in my project.
- Some games, Honkai Star Rail included, still give you a chance to get the limited item even if you lose the 50/50 or 75/25
- Some games allow you to customize which collection of characters/weapons can be chosen from if you lose the 50/50 or 75/25 by allowing you to choose a certain amount from both the standard characters as well as some old, outdated limited characters
- Limited banners generally give you an increased chance of pulling certain four-stars


Because the identity of gacha games comes from their pulling mechanics, many if not most gacha games have fancy animations and music when you roll. These animations take twenty to thirty seconds, and if you had to get to ninety pulls one at a time, it could be really time-consuming. So, gacha games allow you to roll multiple at once too (usually, you roll 10 at once). It shows you what you got one-by-one, and prompts you to go to the next thing you rolled. At the end, it shows you a summary of what you got.

The last thing that I should talk about for this project to make sense is duplicates. When you roll for characters and light cones, you can get duplicates. If you do, you can combine them to make the character/light cone more powerful. In Honkai Star Rail, a character has an Eidolon level, which starts at 0 and raises every time you unlock a duplicate character, raising stats and granting special abilities. A light cone has a Superimposition level, which starts at 0 and you can raise by combining it with a light cone of the same kind, once again raising stats. 

The maximum Eidolon level of a character is 6. All subsequent duplicates give you the pull back. The maximum Superimposition level of a light cone is 5. All subsequent duplicates can not be superimposed, but unlike characters where there is no reason to have more than one instance of the character, there is a reason to have more than one of a kind of light cone, because each light cone can only be equipped by one character.

Also, note that this is not gospel. Gacha games can (and will) deviate from these rules, but this is more or less something to expect.

## My Teensy Weensy Gacha Pulling Simulator

This project contains a small gacha pulling system that allows you to pull for characters and weapons. All characters and weapons are themed to fun computer science concepts and people. It is implemented in Python and is based in the CLI, and contains some differences from the pulling system mentioned earlier. Let us go over the similarites and differences.

In a standard gacha game, pulls are rather difficult to get. In gacha games, you can buy pulls with real money or get them gradually by playing the game (technically, the thing that you get with real money or by playing the game is an intermediate currency that directly translates to pulls, but that is rather difficult to explain). In this implementation, you can get as many pulls as you want, free of charge. All you have to do is go to the marketplace, tell the program how many pulls you want, and it will give you that amount of pulls. The reason I did this was because what I wanted to implement was the pulling system, not the actual gameplay. And, you'll probably notice that, since I said that pulls are called different things in different gacha games, I have called pulls "empty variables," as a nod to the coding concept of "variables."

In addition, I have not implemented any five-star weapons (light cones), at least not right now, meaning there is no limited banner for weapons (and all weapons currently in the program are three-star or four-star). There is also no standard banner for five-star characters. I have only implemented the standard-banner characters (not the actual banner) so that I could get the fifty-fifty to work. All items in the game are in database.py.

Then, your data does not save. I have not implemented any semblance of data storage, meaning that when you terminate your program, everything is gone. A database was not important to me when making this project, and it would take time away from the gacha pulling mechanics, which was what actually mattered.

In here, there is no limit for eidolons or superpositions, and instead of creating special abilities for each eidolon/superposition, each just increases the basic stats of the character/weapon.

In addition, while soft pity is a hazy concept in gacha games, I have implemented it here. If you go 75 pulls without a five-star, the chance of getting a five-star doubles from 0.6% to 1.2%.