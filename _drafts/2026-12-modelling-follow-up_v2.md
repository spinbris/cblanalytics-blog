---
title: "Analysts don't build spreadsheets any more"
description: "The spreadsheet stays. Hand-building it doesn't. How I now build financial models with my own judgement, Python, Excel and AI working together, and who checks the numbers."
author: "Steve Parton"
date: "2026-12-08"
categories: [Financial Modelling, DCF, Project Finance, Claude, Vibe Analytics, Model Risk]
image: images/hero.png
draft: true
---

<!-- v2 04/12/2026: Steve's 03/12 edits plus Claude's suggested fixes, for iteration. Steve's original is 2026-12-modelling-follow-up.qmd, untouched. Date is a placeholder. -->
<!-- IMG SLOT: hero (house theme, new variant for this post) -->

Software engineers have largely stopped typing code. They decide what the software should do, AI writes it, and they review, test and sign it off. Financial modelling is going the same way. Analysts are going to stop hand-building spreadsheets. I already have, and I doubt I am the only one. I use a mix of AI, Excel, Python and a few reporting and analytics tools. Others will pick different tools, but the shift is the same.

This post is about the three-statement, whole-of-life project finance model, but the approach works for most Excel-style modelling. I have recently used it on corporate research, construction risk (QRA/SRA) and IFRS 16 lease accounting. In each case the spreadsheet stays. Stakeholders and auditors still want to open a cell and see how a number was built. Excel is also a good front end for the whole process, and finance people already know it.

I have been working this way for about a year. I am a finance person, not a programmer, and I have not written a line of the Python by hand. My job is deciding what the model should do, what method it uses and whether the answers make sense. Claude (the AI I use) drafts a brief, we discuss it, and I approve it. Claude then writes the code, in Python, Excel or both, under a process with set gates, including independent review. I review and sign off at every gate, so this is still a human-in-the-loop approach, not a fully automated one.

## Two models, one tool

A project starts as a blank Excel template: fill in the blue cells, and the tool turns it into the spec that both models are built from.

On financial modelling assignments I have always built two models as a check against errors. I still do, but now Claude builds both, as two separate calculations of the same spec:

- A Python engine made of reusable modules, shown in reports (HTML, Word and PDF) and on the Excel Dashboard, with the extra analytics Python makes possible.
- An Excel model exactly as you would expect: formula driven from the input assumptions, with the usual checks and balances.

A Python reconciliation then compares the two models line by line. Any difference is either traced to a change, which goes through approval, or flagged as a discrepancy to be fixed.

Excel is the control point for both. The analyst works in the workbook as they always have. It can also be used on its own, without reconnecting it to the Python engine, though it is a much stronger tool when it is. Similarly, the Python app is also stand-alone from the Excel model, until the analyst wants to reconcile and update. This process is run from the spreadsheet, using Python code connected to Excel using the xlwings add-in.

![The Excel Dashboard sheet, with the Feasibility Model ribbon across the top. The "Excel and Python" table shows the workbook and the Python engine giving the same NPV and IRR.](2026-12-modelling-images/dashboard.png)

## Where the model is now

In July I wrote about [a model you can regenerate](../2026-07-31-a-model-you-can-regenerate/): a project finance model generated from one config file, with Excel in front and a Python engine behind. Press the button twice and you get two identical workbooks. Since then it has moved on in three ways that matter to anyone who would use it.

1. It is no longer only a renewables model. The shared spine (timing, escalation, capex, debt, tax, equity, cash flow, valuation) now carries three certified asset types: wind, solar and a toll road. The toll road tested the idea that most of a model is the same model. Its engine room runs on traffic instead of generation, and it shares the same debt, tax and valuation spine.

2. An analyst can run it without touching code. Everything runs from a ribbon in Excel: check the model, apply changes, run analytics, make the report, update everything. Edit the blue input cells, save, and apply the changes. The tool lists each changed assumption with its old and new value and does nothing until you say yes. Then it regenerates both models, re-runs the checks and keeps the previous version.
<!-- CHECK: ribbon add-in is proven on Windows; on the Mac the folder launchers are still the route. -->

3. The report writes its words around the numbers without retyping them. The analyst's commentary lives in its own file and refers to figures by name, so when the model changes the report updates and the words still match. A reference to a figure that does not exist stops the report instead of printing a gap.

![The Python report header for the same model: headline results, with the date it was prepared and the model version it came from.](2026-12-modelling-images/report-header.png)

Next, I want to start from models that already exist. The idea is to read an old spreadsheet's method (the row formulas and how the blocks connect, not its numbers) and draft a spec from it, so a new kind of project can start from the model a client already has. Each new type still has to pass the same certification. It is early, but it looks promising.


## So who checks the numbers?

Always among the first questions to be asked, especially when an auditor is likely to show up.

If the method is wrong to begin with, the Excel model and the Python engine will agree with each other and both be wrong. That was always the case. A hand-built spreadsheet with the wrong method is just as wrong, and it usually has formula errors layered on top. Model risk did not arrive with AI. What has changed is that the method can now be checked: it is written down in one config file and in code that can be read and tested, instead of being spread across forty tabs of formulas. I think of the checking as three lines of defence, which will be familiar to anyone in a regulated business.

The first line is the models' own checks and the reconciliation between them. The Python code carries its own tests, and the Excel model has the usual checks for accuracy and reasonableness. The two are reconciled on every change, with changes clearly identified and documented. If a check cannot run for any reason, it says so as NOT RUN. It never shows a pass it did not earn.

![The trust panel printed in every report: the Excel model and the Python engine are compared at each render, and the result is stated, not assumed.](2026-12-modelling-images/report-trust-panel.png)

Changes are then controlled in two ways. A structural change goes through an authorised change request, because the Python side is the source of truth for structure. A change to an assumption is made in Excel, which is the source of truth for inputs, and needs only the analyst's sign-off before both models are regenerated. Every workbook carries a stamp saying which version of the spec built it, and every report carries the time it was made and the model version it came from.

The second line is independent review. A fresh AI reviewer that did not build the model checks the method and the results on every significant change. It can share the builder's blind spots, so it sits alongside checks against outside references, and a full independent model review where the stakes call for it.

The third line is me. I choose the method, I review the outputs against what I know of how projects behave, and nothing goes to a client until I have signed it. The AI decides no numbers. By the time a model is produced, it is no longer in the room. From then on, only the Python and Excel models and the analyst are involved.

<!-- [STEVE: optional line on how this compares with model review in your past roles.] -->

## What this means for the analyst

The long dead stretch at the start of a big model, all that plumbing before the three statements first balance, is mostly gone. The analyst starts on the real job on day one: questioning the assumptions, testing the structure against the deal, and explaining what the numbers mean.

The skills shift with it. Knowing how to build an `INDEX`/`MATCH` (or XLOOKUP) across fifty sheets matters less. Knowing what a model should do, how to specify it, how to test it and when not to believe it matters more. Those were always the senior skills. Now they are most of the job.

The model is the tool. The analysis is the work, and that is what CBL Analytics offers: building and running models this way for a project or a transaction, reviewing an existing model, or setting a team up to work this way and supporting them while they do.

Next: the same method applied to construction risk, in a short video walk-through of the [Tropic Ridge](https://tropicridge.cblanalytics.com) risk dashboard.

*Tropic Ridge and the other example projects are synthetic. Everything here is for analytical and illustrative purposes only, not investment advice.*
