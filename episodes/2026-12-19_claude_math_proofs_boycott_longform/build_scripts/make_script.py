
import json
S = []
def seg(**k): S.append(k)
seg(id="hook", kind="photo", img="code_obf", big="41 AI MATH PROOFS", sub="SCRAMBLED LEAN CODE · WHY DID MATHEMATICIANS REVOLT?",
    text="Forty-one A.I. math proofs, in scrambled code. Why did mathematicians revolt?",
    src="Source: MIT (Andrew Sutherland) · Clash Report · i10X News", hook=True)
seg(id="i01", kind="intro", text="Welcome to PARAVION X: daily updates on what's happening around the world, and whether the news is real or fake.")
seg(id="h02", kind="photo", img="alpoge", img2="code_split", big="PROOFS NO ONE COULD READ", sub="LEVENT ALPÖGE · ANTHROPIC · ANNOUNCED 7 DECEMBER 2026",
    lower=["LEVENT ALPÖGE", "Mathematician at Anthropic"],
    text="On December seventh, twenty twenty-six, Levent Alpöge, a mathematician at Anthropic, announced that he and a colleague who is still anonymous had used Claude to prove the abc conjecture and dozens of related results. The statements came first. The proofs came five days later, as millions of lines of computer code with every name scrambled. By December eighteenth, more than three hundred and eighty people had signed an open letter urging mathematicians to stop working with him. Then, he apologized. One quick clarification: if you've seen headlines about Anthropic's one hundred million dollar Claude Conjectures, that's a separate biology initiative, not this math story. In this video: what the forty-one claims are, why the code looked deliberately scrambled, what an independent check at MIT confirmed, why the letter spread so fast, and what his apology finally revealed.",
    src="Source: Clash Report · Türkiye Today · Business Insider · Photo: Marlene Ruf / MFO, CC BY-SA 2.0 de")
seg(id="c1", kind="chapter", n="01", label="THE 41 CLAIMS", img="board1", text="Chapter 1. The forty-one claims.")
seg(id="a01", kind="photo", img="riemann", img2="zeta", big="FROM RIEMANN TO ABC", sub="RIEMANN HYPOTHESIS PROOF CHECKED IN NOVEMBER 2026",
    text="To understand the fight, go back a few weeks. In November twenty twenty-six, the Lean community certified a proof of the Riemann Hypothesis, one of the most famous open problems in mathematics, that Alpöge found with Claude. It asks where a special function's zeros sit, and it has resisted mathematicians for more than a century and a half. Then, on December seventh, came a much bigger batch: the abc conjecture, proposed in nineteen eighty-five, along with Vojta's conjecture, the effective Mordell conjecture, and a long list of related results.",
    src="Source: Clash Report · OfficeChai · MIT (Andrew Sutherland)")
seg(id="a02", kind="photo", img="lean_grh1", img2="code_readable", big="WHAT IS LEAN?", sub="A PROOF ASSISTANT THAT CHECKS EVERY LOGICAL STEP",
    text="These claims were written in Lean, a proof assistant. Think of it as a strict referee: a computer checks that every logical step follows the rules, so a proof either passes or it doesn't. But here's the catch. Lean can certify that a formal statement is proved. It cannot, by itself, tell you that the formal statement means exactly what mathematicians mean by the classic conjecture. And when Alpöge announced the results, the proofs themselves were not included. Just the statements.",
    src="Source: i10X News · MIT (Andrew Sutherland) · Türkiye Today")
seg(id="a03", kind="photo", img="server1", img2="code_obf2", big="FIVE DAYS OF WAITING", sub="7 DEC: STATEMENTS ONLY · 12 DEC: THE PROOFS ARRIVE",
    text="For five days, mathematicians asked where the proofs were. Then, on December twelfth, Alpöge sent fourteen packages of Lean code to Andrew Sutherland, a mathematician at MIT, for independent verification. The same day, OpenAI announced its own results on several of the same problems, including the abc conjecture and Vojta's conjecture. The race between the big A.I. labs had spilled straight into pure mathematics.",
    src="Source: Türkiye Today · i10X News · Business Insider")
seg(id="c2", kind="chapter", n="02", label="THE SCRAMBLED CODE", img="code_obf", text="Chapter 2. The scrambled code.")
seg(id="b01", kind="photo", img="code_split", img2="code_obf", big="14.58 MILLION LINES", sub="15 LEAN PROJECTS · 100,327 MODULES",
    text="What Sutherland received was enormous. Counted project by project, the proof files and everything they import add up to more than one hundred thousand modules and about fourteen point five eight million lines of Lean. That's more than three times the size of OpenAI's Lean release that same week. But size wasn't the problem. The names were. Every folder, file, module and theorem name had been replaced with random-looking strings of characters.",
    src="Source: MIT verification report (Andrew Sutherland) · i10X News")
seg(id="b02", kind="photo", img="code_obf2", img2="board3", big="282,317 CODED NAMES", sub="READABLE TO A COMPUTER · OPAQUE TO HUMANS",
    text="For a computer, that doesn't matter. Lean doesn't care what a theorem is called. For a human, it matters enormously. Names are how mathematicians find their way around a proof, see which ideas are being used, and check that the definitions really match the problem. To make the code readable, Sutherland published a cleaned-up edition on GitHub. Two thousand one hundred ninety-three key names were chosen one by one, and a dictionary mapped the remaining two hundred eighty-two thousand three hundred seventeen coded names to readable words.",
    src="Source: MIT verification report · Clash Report")
seg(id="q01", kind="quote", bg="board2", quote="The goal of a proof is not just a certificate, right? We also would like to understand why things are true.",
    who="DANIEL LITT · MATHEMATICIAN, UNIVERSITY OF TORONTO",
    text="Daniel Litt, a mathematician at the University of Toronto, put the objection simply. He said the goal of a proof is not just a certificate. We also would like to understand why things are true.",
    src="Source: Business Insider (Dec 17, 2026)")
seg(id="b03", kind="photo", img="board2", img2="lean_grh2", big="\"EXTERNALIZABILITY ASAP\"", sub="ALPÖGE'S FIRST EXPLANATION DIDN'T CALM CRITICS",
    text="When critics on X questioned the renaming, Alpöge replied that programmatic replacement ensures externalizability as soon as possible, and said he did not understand this incredible anger. Many readers found that answer hard to follow, and Professor Lozano-Robledo later argued that it didn't really explain the renaming at all. And if you're enjoying this breakdown, subscribe to PARAVION X. It's free, and it really helps the channel. Now, here's what the independent check actually found.",
    src="Source: Clash Report · Türkiye Today", cta=True)
seg(id="c3", kind="chapter", n="03", label="THE MIT CHECK", img="mit", text="Chapter 3. The MIT check.")
seg(id="d01", kind="photo", img="mit_night", img2="lean_grh1", big="ALL 41 STATEMENTS PASS", sub="448 CHECKS · 5 LEAN KERNELS · REPORTED 14 DEC",
    text="Sutherland's verification report says all forty-one published statements are proved in these projects, by fifty-nine theorems in fifty-six proof files. Every one of four hundred forty-eight checks passed, across two comparison checkers, five Lean kernels and another checking tool, along with fifty full replays. Every target depended only on Lean's three standard axioms. On December fourteenth, he reported that Lean accepted proofs of all forty-one statements.",
    src="Source: MIT verification report (updated Dec 16) · Clash Report")
seg(id="d02", kind="photo", img="code_readable", img2="mit", big="62 MORE THEOREMS FOUND", sub="60 STANDALONE STATEMENTS PASSED 480 MORE CHECKS",
    text="He also found sixty-two further theorems inside the files that had never been announced. Sixty of them, written as standalone statements, passed four hundred eighty more checks. But his summary ends with a crucial warning. These checks show that Lean accepts proofs of the published statements. Whether those statements say what is intended is a separate question, not settled there. So the machine said yes. The human question was still open.",
    src="Source: MIT verification report · i10X News")
seg(id="c4", kind="chapter", n="04", label="THE 380+ LETTER", img="signatures", text="Chapter 4. The letter signed by more than three hundred and eighty.")
seg(id="e01", kind="photo", img="uconn", img2="signatures", big="\"STOP COLLABORATING\"", sub="OPEN LETTER BY PROF. ÁLVARO LOZANO-ROBLEDO · 16 DEC",
    text="On December sixteenth, Álvaro Lozano-Robledo, a mathematics professor at the University of Connecticut, published an open letter. It urged mathematicians to stop collaborating with Alpöge, accused him and Anthropic of anti-scientific behavior, and asked Anthropic to explain what he called a mockery of science and mathematics. It also asked the Lean community not to process what it called maliciously obfuscated code.",
    src="Source: Clash Report · Türkiye Today · i10X News · Photo: Carol M. Highsmith, public domain")
seg(id="e02", kind="photo", img="signatures", img2="board1", big="380+ SIGNATURES", sub="INCLUDES COLUMBIA'S MICHAEL HARRIS · CNRS'S PÉREZ-MARCO",
    text="The signatures piled up fast. By December eighteenth, more than three hundred and eighty people, many of them mathematicians, had signed, with one report counting three hundred eighty-three. Among them were Columbia University's Michael Harris and Ricardo Pérez-Marco of the CNRS in France. Harris wrote that he would find it hard to be in the same building as Levent unless he is behind bars, while also calling the episode incredibly enriching for the subject matter of mathematics.",
    src="Source: Clash Report · Türkiye Today (citing MLQ)")
seg(id="e03", kind="photo", img="perimeter", img2="alpoge2018", big="MORE THAN ONE LETTER", sub="CREDIT CONCERNS · AN ADVISORY GROUP'S STATEMENT",
    text="The letter also raised older complaints about credit, including elliptic curves built on work by Noam Elkies and Zev Klagsbrun that were released without credit to them until an independent researcher reconstructed the examples. And it wasn't the only pushback. Business Insider reported that an advisory group on math and A.I. issued a rare statement asking Anthropic to release results more professionally. Harvard mathematician Melanie Matchett Wood asked how much of this was public relations versus an effort to support mathematics. Anthropic had not published an official response to the letter.",
    src="Source: Türkiye Today · Business Insider · i10X News")
seg(id="c5", kind="chapter", n="05", label="THE APOLOGY", img="crypto_lock", text="Chapter 5. The apology.")
seg(id="f01", kind="photo", img="alpoge2018", img2="alpoge", big="\"SOMETHING UNDERSTANDABLE\"", sub="LONG POST ON X · FRIDAY 18 DECEMBER 2026",
    text="Then, on Friday, December eighteenth, Alpöge posted a long message on X. It began: my behavior has been somewhat unusual this past month. It is probably time I wrote something understandable. He apologized to mathematicians for his confusing posts and for proofs they couldn't follow. And he finally explained why the key idea had been missing.",
    src="Source: Business Insider (Dec 18, 2026) · OfficeChai (Dec 19, 2026)")
seg(id="f02", kind="photo", img="crypto_board", img2="crypto_lock", big="THE CRYPTOGRAPHY FEAR", sub="\"THE DEFINITION\" HELD BACK · SAFETY REVIEW",
    text="He calls that key new idea behind the abc proof The Definition. In his words: while The Definition is pure mathematics, we had some concern it could accelerate cryptographic research, and so were erring on the side of caution and not releasing the arguments until we could further investigate their implications safely. Much of today's online security relies on certain number theory problems being hard to solve. A powerful new tool in that area is exactly the kind of thing security researchers would want to examine first.",
    src="Source: OfficeChai · Business Insider · Photo: David Malone, CC BY 4.0")
seg(id="f03", kind="photo", img="crypto_lock", img2="code_obf", big="WHY THE CODE WAS SCRAMBLED", sub="SAFEGUARDS BLOCKED CLEAN-UP · \"I APOLOGIZE MASSIVELY\"",
    text="He also said those same cryptography safeguards made it a tremendous struggle to get Claude to clean up the Lean code. The only thing that worked, he wrote, was to drop to a weaker model and operate programmatically. In haste, that is what I sent. This was obviously a mistake, and I apologize massively. He added that his colleague Luke Sernau has since produced much higher quality Lean for all of the results. Notably, the post doesn't give a date for releasing The Definition itself.",
    src="Source: OfficeChai (Dec 19, 2026) · Business Insider")
seg(id="c6", kind="chapter", n="06", label="REALITY CHECK", img="board1", text="Chapter 6. Reality check. What is real, and what is still unconfirmed?")
seg(id="v1", kind="verdict", claim="Lean accepted proofs of all 41 announced statements", verdict="REAL",
    why="MIT's Andrew Sutherland: all 448 checks passed · report updated Dec 16", bg="lean_grh2", counter="1/3",
    text="Fact check one of three. Lean accepted proofs of all forty-one announced statements. Real. MIT's Andrew Sutherland checked them, and every check passed.")
seg(id="v2", kind="verdict", claim="That settles the abc conjecture for good", verdict="UNCONFIRMED",
    why="Lean checks the formal statements, not whether they match the classical conjecture", bg="board3", counter="2/3",
    text="Fact check two of three. That settles the abc conjecture for good. Unconfirmed. Sutherland himself noted that whether the formal statements say what is intended is a separate question, and mathematicians are still reviewing it.")
seg(id="v3", kind="verdict", claim="Anthropic has officially responded to the letter", verdict="FAKE",
    why="No official company response reported as of Dec 18 · i10X News, Clash Report", bg="server2", counter="3/3",
    text="Fact check three of three. Anthropic has officially responded to the letter. Fake, as of the latest reports. The apology came from Alpöge himself, and Anthropic had not published an official corporate response.")
seg(id="g01", kind="photo", img="code_split", img2="signatures", big="THE REAL QUESTION", sub="WHO DECIDES WHEN SECURITY-SENSITIVE MATH GOES PUBLIC?",
    text="So why did mathematicians revolt? Not because the proofs failed. The machine checks passed. They revolted because the proofs arrived without readable explanations, and because a proof is supposed to help people understand why something is true. The apology added a new twist: a fear that pure mathematics could touch cryptography. That leaves a question nobody has answered yet. When A.I. produces math that might affect security, who decides when it is made public, and in what form?",
    src="Source: OfficeChai · Business Insider · Clash Report")
seg(id="out", kind="outro", photo="alpoge", name="LEVENT ALPÖGE", role="Anthropic · apology posted 18 Dec 2026",
    q="Should AI labs be required to release readable math proofs",
    text="Should A.I. labs be required to release readable math proofs? Yes or no? Comment below. Stay tuned for further updates, and subscribe to PARAVION X for more.")
json.dump({"title": "Claude's 41 AI Math Proofs Spark a Mathematician Revolt — Why Did He Apologize?", "voice": "bm_george", "segments": S},
          open("script.json", "w"), ensure_ascii=False, indent=1)
w = sum(len(s["text"].split()) for s in S)
print("words", w, "segments", len(S))
print("hook words", len(S[0]["text"].replace(",", "").split()))
