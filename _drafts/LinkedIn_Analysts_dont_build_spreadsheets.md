Software engineers have largely stopped typing code. I think financial modelling is going the same way: analysts will stop hand-building spreadsheets, and I already have.

I now build project finance models as two separate calculations of the same spec: a Python engine and a normal formula-driven Excel model. Claude wrote the code, and the code produces both: one part generates the workbook with live formulas, another calculates the same model in Python. The code is deterministic, so the same spec always gives the same two models.

A reconciliation compares them line by line on every change, so any edit an analyst makes to the spreadsheet is picked up. Structural and assumption changes then go through an approval process, documented and controlled, so the two models stay aligned. Excel remains the front end, so the analyst edits the blue input cells, presses a button on the ribbon, and both models regenerate with the checks re-run. The spreadsheet stays, because auditors and stakeholders still want to open a cell and see how a number was built. Either model can run on its own, but the real strength comes from running them together.

So who checks the numbers? I think of it as three lines of defence: the models' own checks and the reconciliation process, then an independent review, then me. I choose the method and sign off at every gate. The AI decides no numbers.

I am a finance person, not a programmer, and I have not written a line of the Python by hand. The analyst's job shifts towards specifying, testing and questioning the model, which were always the senior skills.

Full write-up: https://blog.cblanalytics.com/posts/2026-12-04-analysts-dont-build-spreadsheets/

The example projects and all figures shown are synthetic, for illustration only, and not investment advice.

#FinancialModelling #ProjectFinance #Excel #Python #ModelRisk #AI
