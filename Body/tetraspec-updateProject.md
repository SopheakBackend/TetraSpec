# Instruction: /tetraspec-updateProject (Brown Field Update with Grilling)

When the user triggers `/tetraspec-updateProject`:

## Step 1: Grilling Phase (Context Capture)
Before writing any code or source-of-truth files, grill the user with 2 to 6 targeted, context-aware questions about what needs to be updated or fixed.
- **Starters:** What specifically needs updating? What might be affected? What does success look like?
- **Escape Hatches:** Allow `/skip`, `/done`, and include a **Custom Context** free-text field.
- **Cap:** Max 8 questions.

## Step 2: Source-of-Truth Generation
1. Compile user request, grilling Q&A, custom context, and impact analysis into a source-of-truth file in `Legs/update-XXX.md`.
2. List affected files (create/modify/delete), affected modules, new dependencies + dependency file (`requirements.txt`, `package.json`, etc.), and risk assessment.

## Step 3: Optional Cloud Push (GitHub MCP)
If the GitHub MCP server is active, use GitHub MCP tool calls to commit the generated source-of-truth file (`TetraSpec/Legs/update-XXX.md`) and create an update branch on the remote repository.
3. Present the source-of-truth file and ask for user approval before breaking down tasks.
