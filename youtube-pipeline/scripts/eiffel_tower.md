# The man who sold the Eiffel Tower (HyperFrames story short)

## 5 hooks (prompt: open with the viewer's problem, promise one clear result, never mislead)
1. This man sold the Eiffel Tower for scrap. And the buyer never went to the police.  <- used
2. Would you buy the Eiffel Tower if a government official offered it to you? One man did.
3. The greatest con in history needed no gun and no money. Just one fake letter.
4. How do you sell something you don't own? Ask the man who sold the Eiffel Tower.
5. In 1925, someone bought the Eiffel Tower. Here's why he never told a soul.

Re-hook at about the halfway mark: "But here's the genius part."

## Script for ElevenLabs (Archer)
```
This man sold the Eiffel Tower for scrap. And the buyer never went to the police.

Paris, nineteen twenty five. Con man Victor Lustig reads that the tower is rusting, and costly to repair.

So he poses as a government official, forges official letters, and invites six scrap dealers to a secret meeting at a luxury hotel.

His pitch? The city will tear the tower down, and the best bid wins seven thousand tonnes of iron.

But here's the genius part.

One dealer, Andre Poisson, seems unsure. So Lustig hints that he wants a bribe.

Now Poisson is convinced. Who would fake asking for a bribe?

He pays. Lustig flees to Vienna with a suitcase of cash.

And Poisson? He's too embarrassed to tell the police.

A month later, Lustig came back, and tried to sell it again.

Would you have fallen for it? Follow for more finance history.
```

## Build
    cd youtube-pipeline/hyperframes
    ffmpeg -i ../narration/eiffel_tower.mp3 -af atempo=1.15 -ar 24000 -ac 1 /tmp/eiffel_1.15x.wav
    python3 build_story.py lustig /tmp/eiffel_1.15x.wav --render ../videos/eiffel_tower_archer.mp4

## Upload copy (eiffel_tower_archer.mp4)
YouTube title: He sold the Eiffel Tower… and the buyer never told police 🗼 #shorts

YouTube description:
In 1925, con man Victor Lustig posed as a government official and "sold" the Eiffel Tower for scrap. The buyer was too embarrassed to go to the police, so Lustig came back and tried to sell it again. Would you have fallen for it? Tell me in the comments. Follow Doolian Dollars for more finance history.
#shorts #history #scam #finance #paris

TikTok description:
He sold the Eiffel Tower 🗼 and the buyer never told the police. Would you have fallen for it? 👇 Follow for more finance history #history #scam #finance #paris #learnontiktok
