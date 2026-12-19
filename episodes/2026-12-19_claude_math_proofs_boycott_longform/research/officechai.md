Page image: https://officechai.com/wp-content/uploads/2026/11/fa847675-6117-4dc3-9e70-3bf4671c309e-1024x575.png

Levent Alpöge Says "The Definition" Behind His abc Proofs Was Held Back Over Cryptography Fears, Apologizes For Scrambled Lean Code

# Levent Alpöge Says “The Definition” Behind His abc Proofs Was Held Back Over Cryptography Fears, Apologizes For Scrambled Lean Code

 December 19, 2026 December 19, 2026 OfficeChai Team

The Anthropic mathematician says Claude’s own cryptography safeguards made it hard to clean up the proofs, and that he fell back to a weaker model to produce the code he sent for verification.

For two weeks, mathematicians have been asking Levent Alpöge one question: why did his biggest results arrive as statements with no proofs, and then as code that was scrambled to the point of being unreadable? He has now answered, and the answer has more to do with cryptography than with competition.

In a long post on X that begins “It is probably time I wrote something understandable,” the Anthropic mathematician says that the key new idea behind his claimed proof of the abc conjecture, which he calls “The Definition,” was held back because he and his collaborator worried it could speed up cryptographic research. He also says that Claude’s safeguards on cryptography and related mathematics made it extremely difficult to get the model to clean up the formal proofs, and he apologizes for the state of the code he sent out.

“The safe development of artificial intelligence is the principal thing that matters,” he writes.

## The Definition

Alpöge’s explanation starts the day after his Riemann Hypothesis result. He says he felt “quite down” once it was done, and wondered what came next. He and his “still-anonymous-for-now colleague” then realized that the abc conjecture was within reach, “after all that fighting for multiplicity over the integers,” and that it would follow “à la Mason-Stothers.”

That reference explains where the idea came from. The Mason–Stothers theorem is the version of the abc conjecture for polynomials, and it has been proved for decades. Its short proof works because polynomials have derivatives, which let you count how many times a root repeats: its multiplicity. Ordinary integers have no derivative, and so no obvious way to measure multiplicity. That gap is one reason abc for whole numbers has stayed open since Masser and Oesterlé proposed it in 1985.

Alpöge is suggesting that the work on the Riemann Hypothesis had already produced a usable notion of multiplicity for the integers. In his November note he described Claude proposing a chain of “theta lifts” as a stand-in for the multiplicity used in Stepanov’s method for function fields. Once that tool existed, he says, an abc proof that mirrors the polynomial one came into view.

He writes that he had always felt, as a matter of philosophy, that the Riemann Hypothesis would be something like “the last step before one had the ‘right’ definition.” In his words, “the proudest thing I’ve been even remotely involved with indeed worked out, and we got The Definition.”

This matches what Alpöge said on December 7, when he announced the abc results along with Vojta’s conjecture, effective Mordell and a long list of related claims. Back then he said the key thing he searched for and found was the right definition, after which “everything was ready.” What he did not say then was why the definition was missing from what he released.

## Why it was withheld

The new post gives that reason. “While The Definition is pure mathematics, we had some concern it could accelerate cryptographic research,” Alpöge writes, “and so were erring on the side of caution and not releasing the arguments until we could further investigate their implications safely.” He adds that he “explicitly backchannel[ed] these cryptographic concerns.”

The concern is not far-fetched. Much of today’s public-key cryptography relies on number-theoretic problems being hard, and Alpöge describes the material as “complexity theory with number theory.” A new, powerful way to handle multiplicity and arithmetic structure over the integers is exactly the kind of tool that security researchers would want to examine before it is published.

The timing also matters. In early December, Anthropic and OpenAI both disclosed weaknesses that their models had found in deployed cryptography. On December 8, the day after Alpöge’s abc announcement, Anthropic changed its Usage Policy to ban using Claude to develop new ways to break widely used cryptography “or to solve the mathematical problems its security relies on,” with new safeguards live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2. The company warned at the time that the filters could block some legitimate mathematics. Alpöge says Claude has had “robust internal and external safeguards on cryptography and related math for several weeks now,” and that “the events of the past few days have demonstrated the importance of safeguards there.”

This changes how the past two weeks look. Critics had assumed that holding back the definitions was about protecting priority. That reading gained weight when OpenAI released its own proofs of several of the same conjectures on December 12. Alpöge’s account says the main reason was safety review instead. He thanks “those mathematicians who understood why we might be reluctant to immediately publish.”

## The scrambled Lean, explained

The cryptography safeguards also explain the second controversy. When Alpöge sent the full proofs to MIT’s Andrew Sutherland on December 12, the code compiled, but every file, module and theorem name had been replaced with random strings. Critics called this anti-scientific.

According to Alpöge, the internal safeguards made it “a tremendous struggle” to get Claude to clean up the Lean. “Indeed merely handling the mathematics, formal or informal, in any context without refusals had proven quite difficult,” he writes. The only thing that worked was to “drop to a weaker model and operate programmatically,” and that produced the only version he could share on that Saturday morning. “In haste that is what I sent,” he writes. “This was obviously a mistake… and I apologize massively.”

He says something similar happened with the Riemann Hypothesis release. Once it came time to tidy that formalization, Claude “would force a halt if various made-up rules were not satisfied,” and he settled for “suboptimal externalizable Lean that compiled.” That release was about 17.4 million lines. He links to Anthropic’s new research on multi-agent governance, which found that groups of AI agents pile up rules much faster than they retire them. This suggests the “made-up rules” came from agents governing each other inside a multi-agent setup.

In both cases, his colleague Luke Sernau fixed the problem. Sernau had already cut the Riemann proof down to about 76,000 lines, and Alpöge says he has now “produced much higher-quality Lean for all of the results.”

## What it doesn’t settle

The post is likely to calm some critics and not others. It doesn’t name the colleague, give a date for releasing The Definition, or explain why the cryptography concern wasn’t mentioned on December 7 or in Alpöge’s first reply to critics, which put the renaming down to getting the files out quickly. It also comes after an open letter, signed by hundreds of mathematicians, called for mathematicians to stop collaborating with him. And it doesn’t cover the 62 unannounced theorems that Sutherland found inside the release.

Still, it changes the story. The proofs check out, and Sutherland’s runs found that Lean accepts all 41 announced statements. The open question is no longer whether the mathematics is real. It is who decides when mathematics that may affect cryptography is made public, and on what terms.

For mathematics, that is new territory. Theorems have not usually been treated as dual-use technology. Alpöge, whose work Anthropic co-founder Jared Kaplan has called a personal pursuit, now says he is glad the trade-off went the way it did, even though it cost him. “Though I had trouble in a number of the above points, the tradeoff was the correct one,” he writes, “and I am quite happy safety continues to win out.”

He says he is still keen to talk about the material, and he describes the episode as “a formative experience in the safe and effective collaboration with artificial intelligence.” It probably won’t be the last such case. AI systems are now producing results in number theory faster than people can read them, and some of those results touch the mathematics that internet security depends on. Labs, journals and the mathematics community will need ways to review that work before it is released, and right now they don’t have them.

(C) OfficeChai 2026. All rights reserved.