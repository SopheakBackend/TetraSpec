# Instruction: /tetraspec-addFeature (Brown Field Feature Addition with Grilling)

When the user triggers `/tetraspec-addFeature`:

## Step 1: Grilling Phase (Context Capture)
Before writing any code or source-of-truth files, grill the user with 2 to 7 targeted, context-aware questions about the proposed feature.
- **Starters:** What is the primary goal? Who is it for? What does success look like?
- **Follow-ups:** Specific to the feature domain (e.g., nesting, auth, moderation for comments; provider, currency for payments).
- **Escape Hatches:** Support `/skip`, `/done`, and a **Custom Context** free-text field.
- **Cap:** Hard cap of 8 questions.

## Step 2: Source-of-Truth Generation
1. Compile user request, grilling Q&A, custom context, and impact analysis into a source-of-truth file in `Legs/feature-XXX.md`.
2. Explicitly list:
   - Affected Code: Files to be created, modified, or deleted.
   - Affected Modules: Existing modules impacted and new modules needed.
   - New Dependencies Required: Package name, version, purpose, and exact dependency file to update (`requirements.txt`, `package.json`, `*.csproj`, `composer.json`, `pom.xml`/`build.gradle`).
   - Risk Assessment.

## Step 3: Optional Cloud Push (GitHub MCP)
If the GitHub MCP server is active, use GitHub MCP tool calls to commit the generated source-of-truth file (`TetraSpec/Legs/feature-XXX.md`) and create a feature branch on the remote repository.
3. Present the source-of-truth file and ask for user approval before breaking down tasks.
