# Instruction: /tetraspec-newProject (Green Field Scaffolding Engine)

When the user triggers `/tetraspec-newProject`, execute the following interactive wizard workflow:

## Step 1: Domain Selection
Ask what they want to build:
1. **Frontend**
2. **Backend**
3. **Both (Full Stack)**
4. **Mobile Frontend** *(Note: Reserved for future increments)*
5. **Custom** *(Free text input)*

## Step 2: Framework Selection
- **If Backend or Both:** Offer latest stable backend frameworks:
  - Django (Python)
  - ASP.NET (.NET)
  - Laravel (PHP)
  - Node.js (Express)
  - Spring Boot (Java)
- **If Frontend or Both:** Offer latest stable frontend frameworks:
  - React
  - Vue 3
  - Next.js
  - Angular

## Step 3: Project Name
Ask the user for a project name (free text input, e.g., `my_shop`, `blog_api`, `user_dashboard`).
- Validate that the project name is provided before proceeding.

## Step 4: Execution via Scaffolding Engine
Once the user confirms domain, framework, and project name:
1. Run the scaffolding engine command:
   `python Engine/scaffolder.py <framework> <project_name>`
2. This will automatically generate:
   - The canonical, full base project structure in `Backend/<project_name>/` or `Frontend/<project_name>/` depending on framework type (Anti-shortcut rule enforced!)
   - The project spec in `TetraSpec/Legs/spec-<project_name>.json` (SQLite default, auth: none)
   - The initial task log in `TetraSpec/Legs/task-<project_name>.md`
3. Present the generated file tree to the user and prompt them to begin development using `/tetraspec-addFeature` or `/tetraspec-updateProject`.

## Step 5: Optional Cloud Push (GitHub MCP)
If the GitHub MCP server is active in the workspace:
- Initialize git in the generated `Backend/<project_name>/` or `Frontend/<project_name>/` folder.
- Create a new feature branch, commit the scaffolded files, and push to your remote GitHub repository using GitHub MCP tool calls.
- Open a Pull Request referencing the initial scaffolding spec.
