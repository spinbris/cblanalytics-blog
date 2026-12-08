Over late 2025 and early 2026 I built a SEC research app as a AI/Claude learning project. It had about 95,000 lines of (Claude generated) Python code, ten OpenAI agents, a vector database and a hosted UI. I shut it down last week and replaced it with the newer Claude skills and tools, and about 5,000 line of code. I think I can now pretty much bundle the whole lot into a Claude skill, we will see how we go. I have 3 other similar projects, all heading the same direction. Welcome to my future modus operandi, and it is all good.

Instead, with Claude's help, I rebuilt the app in a day: a small Python core (5,000 lines of code) plus a Claude skill and an updated edgartools package, all built with Opus 5.5 as architect and Sonnet 5.5 as builder. The numbers come from code reading the SEC filings, never from the model. Claude writes the narrative into fixed slots and can’t type a figure. It doesn't quite do as much as the original version, but close enough.

Fable 5.2 reviewed it cold, like a model validator. The numbers held to the cent, but it found gaps in the controls around them. Those are fixed now.

The lesson: when AI can redo your analysis, don’t throw your analysis away. Rebuild it on today’s tools. For me, it was also a case or turning a generic app into a personal research tool, which also might be the way things go. Next step is to move as much code as I can to the skill.

Full write-up: https://blog.cblanalytics.com/posts/2026-11-12-retire-the-tool-keep-the-method/