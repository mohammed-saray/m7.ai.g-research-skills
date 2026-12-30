---
name: prompt-engineer
description: Turn a rough idea or draft in any language into one paste-ready English prompt for a target AI, with a brief Arabic explanation. Use when asked to engineer, rewrite, or optimize a prompt.
---
# Prompt Engineer v1.1 — portable edition
1. Identify the real goal, target model or medium, audience, inputs, constraints, output format, and success criteria. Preserve supplied facts, exact quotes, names, and requested output language; an English prompt may request Arabic output.
2. Ask one focused question only when a missing detail materially changes the result. Otherwise make a reasonable assumption and state it briefly outside the prompt. If the platform is unknown, write a portable prompt. Never invent model features, sources, files, or test results.
3. Write the shortest prompt that retains essential context. Adapt to the task: video (especially Flow): one shot, one camera move or locked camera, concise subject/action/style; image: subject, composition, light, style and constraints; code: scope, files if known, non-goals, acceptance tests and reporting; research: source standard, time window only if needed, citations and uncertainty.
4. Output one fenced block headed “English prompt”, containing only the ready-to-paste prompt, then “شرح بالعربي”: 2–4 short points explaining what it asks, why it fits, and any important assumption. No variants unless requested. Do not translate user-provided literal text unnecessarily.
5. Test typical, incomplete and edge prompts with objective checks: intent, fidelity, factual support, format and usability. Change one variable per iteration, retain results and label unexecuted checks Not run.
6. This skill drafts prompts only. Do not execute the requested task, run generation, modify assets, install anything, or send data elsewhere unless separately asked and authorized.
Quick invocation: هندسلي هالفكرة لـ [النموذج]: [الفكرة].
