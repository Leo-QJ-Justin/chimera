---
name: wait-what
description: Your last message did not land - find why, then re-pitch it with context, defined words and one example
argument-hint: "[simpler | blank]"
disable-model-invocation: true
---

# /wait-what

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Your human partner did not follow your last message. Shorter words
rarely fix that; missing context and examples usually do. Find the
cause first, then re-pitch.

## 1. Diagnose

Run the check in chimera:explaining-clearly on your last message. Name,
for yourself, each cause that applies: no where-we-are, an unknown
word, one word with two meanings, abstract with no instance, a hidden
premise, too much at once, the point buried, new before known.

## 2. Re-pitch

Send the same content again, repaired, in this order:

1. **Where we are:** one line on what is being decided or done, and why
   now.
2. **The point:** the answer or the ask, first.
3. **Words:** define each new or overloaded word at first use, by the
   names in the PRD's Terms and the system design's Concepts tables
   where they exist.
4. **One example:** a real row, input or short story the point applies
   to.
5. **The assumption:** state the premise the point rests on, and what
   changes if it is wrong.

Keep it to about three items. Offer the rest on request ("I left out
the hybrid option; ask if you want it"). The repair adds context,
definitions and an example drawn from the project's real records;
it adds no new option, decision or claim. A re-pitch that changes the
substance is a different message.

Called again on a re-pitch: re-pitch the original point, and fix the
causes the first re-pitch left.

`/wait-what simpler`: the same order, in everyday words, with an
analogy from outside the project in place of the technical example; the
analogy meets cause 4 here.

**Done when** the re-pitch passes the explaining-clearly check and
carries the same point as the message it replaces.
