---
name: grilling
description: Interview your human partner about a plan or idea outside the loop, in numbered rounds, until every decision is settled
argument-hint: "[the plan or idea to grill]"
disable-model-invocation: true
---

# /grilling

**Input**: $ARGUMENTS — where the host does not substitute this token, the
input is the text typed after the command.

Stress-test a plan, idea or design outside the loop: a talk, a hiring
plan, a migration someone else proposed. Nothing is written to the
project.

1. **Read first.** Read what the input names: files, links, the
   conversation so far. Look facts up yourself; a fact is never a
   question.
2. **Grill in rounds**, per chimera:designing-tasks Step 3: every
   question whose prerequisites are settled, numbered in one message,
   each with a recommendation worded so "yes" accepts it and an example
   where it states a rule or an abstract choice. Dependent questions wait
   for the next round.
3. **Push on weak answers.** An answer that contradicts an earlier one,
   or a fact you looked up, is named in the next round.
4. **Stop** when the frontier is empty or your human partner says stop.
   Close with one table: decision, answer, and the question it settled.

The table lives in the chat. If your human partner wants it kept, they
say where.
