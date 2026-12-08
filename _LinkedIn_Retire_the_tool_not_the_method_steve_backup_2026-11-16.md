Over late 2025 and early 2026 I built a SEC research app as an AI/Claude learning project. It had about 95,000 lines of (Claude generated) Python code, ten OpenAI agents, a vector database and a hosted UI. I shut it down last week and replaced it with the newer Claude skills and tools, and about 5,000 line of code. I think I can now pretty much bundle the whole lot into a Claude skill, we will see how we go. I have 3 other similar projects, all heading the same direction. Welcome to my future modus operandi, and it is all good.

The app (boothe new and old) produce a synthesised AI report draft containing financial analysis, risk analysis, recent context and executive summary on a chosen stock. In both the old and new versions AI did the build, and inside the app AI synthesised the reports, which it is very good at. It is kept away from the numbers. Every figure comes from Python code reading the SEC filings through the edgartools library, which has moved on a long way since the version I used for the original app, so the numbers are fully deterministic. It still requires human in the loop, although much less so. 

Fable 5.2 reviewed the new app cold - it has just been released so why not. The numbers held to the cent, but it found gaps in the controls around them. Those are fixed now.

The lesson: when AI can redo your analysis, don’t throw it away. Rebuild it on today’s tools and see where it takes you. For me, it was also a case of turning a generic app into a personal tailored research tool, which might be the way things go, at least for me.

As mentioned, next step is to package it as one self-contained Claude skill, code bundled in, still deterministic.

Full write-up: https://blog.cblanalytics.com/posts/2026-11-12-retire-the-tool-keep-the-method/