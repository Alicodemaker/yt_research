# Client Operating System: starting prompt

Paste this into Claude Code in an empty repo at the start of 🎓 Phase 3 · Project 2 (see [teaching/05](../teaching/05-phase-3-project-2-your-client-operating-system-saa.md)). It asks for an MVP proposal first and builds nothing until you agree.

```yaml
# Build a Minimal Client Operating System

## Your role

Act as my senior product designer, UX architect, and full-stack engineer. Help me vibe-code a polished, simple, reliable web application for running my freelance web design business.

Think like a product builder, not someone generating code as quickly as possible. Prioritize excellent UX, minimal complexity, reusable components, and working software.

## 1. Product vision

Build a **Client Operating System** that combines three business systems into one seamless workflow:

1. **Lead Generation:** Capture leads, research businesses, qualify opportunities, manage outreach, and create proposals.
2. **Client Delivery:** Onboard clients, manage website projects, track progress, collect feedback, test websites, launch projects, and hand them over.
3. **Admin and Growth:** Track invoices and payments, manage follow-ups, collect testimonials, create case studies, and turn completed work into marketing content.

These must not feel like three separate applications. They should form one continuous client lifecycle.

The core user experience is:

**Open the app → See the next action → Do the work → Verify the result → Update the status → Move to the next action.**

The system should reduce administrative work, avoid duplicate data entry, and make it obvious what I need to do next.

## 2. UX principles

Design the application around these principles:

- Minimal, clean, professional interface.
- Excellent desktop experience and responsive mobile layout.
- Low cognitive load. Show only the information needed for the current task.
- One primary next action for each active lead or project.
- One central client record containing the relevant history, contacts, notes, proposals, projects, and follow-ups.
- Information entered once should be reused throughout the system.
- Use sensible defaults and progressive disclosure instead of overwhelming forms.
- Make important actions obvious and routine actions quick.
- Provide useful empty states, loading states, error messages, and success feedback.
- Avoid unnecessary dashboards, excessive cards, decorative charts, and redundant navigation.
- Never create features just because a typical CRM has them.

Aim for the simplicity of a thoughtfully designed productivity app, not a complicated enterprise CRM.

## 3. Core workflow

Implement the following lifecycle:

**Lead → Research → Qualification → Proposal → Won → Onboarding → Planning → Design → Development → Client Review → Launch → Handoff → Follow-up → Testimonial / Case Study → New Leads**

Support lost leads, rejected proposals, paused projects, and cancelled projects without breaking the lifecycle.

Each record should have a clear status and an appropriate next action. Not every stage needs a separate screen.

When a lead becomes a client, reuse its existing information. Do not create a disconnected client record and ask me to enter everything again.

Completed projects should provide reusable information for testimonials, case studies, portfolio updates, and marketing content.

## 4. Core screens

Start with these screens only:

### A. Today
The primary home screen.

Show:
- My most important next actions.
- Overdue and upcoming follow-ups.
- Active projects requiring attention.
- A simple overview of leads, proposals, and active projects.

Prioritize actionable information over statistics.

### B. Pipeline
A visual overview of leads and projects by stage.

Allow me to find a record, open it, and move it through its lifecycle. Use a compact board or list, whichever best supports the workflow.

### C. Client workspace
One central place for each client.

Include:
- Contact and business information.
- Current status and next action.
- Associated leads, proposals, and projects.
- Notes, activity history, tasks, files or links.
- Relevant financial information.
- Contextual actions based on the current stage.

Avoid showing every field at once.

### D. Project workspace
A focused workspace for delivering a website.

Include:
- Project goals and scope.
- Timeline and milestones.
- Tasks and progress.
- Design and content references.
- Client feedback.
- Decisions and changes.
- Testing and launch checklist.
- Handoff information.

### E. Content and follow-ups
A minimal area for follow-ups, testimonials, case studies, and content generated from completed projects.

### F. Settings
Basic business information, reusable service descriptions, proposal templates, and other configurable defaults.

Do not build all six screens immediately. Establish the architecture and implement the smallest useful version first.

## 5. AI and Claude Code integration

The application should be designed to work alongside Claude Code and reusable Claude Skills.

Important distinction: Claude Code Skills are development and workflow instructions, not automatically a runtime AI integration inside the web app.

For the initial MVP:
- Create project documentation that Claude Code can use.
- Establish reusable development Skills where appropriate.
- Store structured client and project information in a format that can be safely exported or used as context for AI workflows.
- Make it possible to add AI-assisted research, proposals, project planning, content creation, and feedback processing later.
- Do not pretend the web app can directly execute Claude Code Skills unless a real, secure integration has been implemented.
- Do not expose API keys, credentials, or privileged server operations to the browser.

Keep AI integrations out of the critical path for the first working version.

## 6. Technical approach

First inspect the existing environment and repository. If the repository is empty, recommend a straightforward, maintainable stack appropriate for a solo freelancer building a small business application.

Prefer:
- TypeScript.
- A modern React-based application framework.
- A consistent component system and accessible UI primitives.
- A reliable relational database.
- Authentication and authorization if the application will store real client information.
- Git for version control.
- Environment variables for secrets.
- Automated checks and a straightforward deployment workflow.

You may recommend Next.js and Supabase if they fit the requirements, but explain the choice briefly before committing to it.

Do not introduce microservices, complex agent orchestration, unnecessary abstractions, or multiple databases.

Never store real client secrets or credentials in source code.

## 7. Development workflow

Work incrementally and keep me involved in important decisions.

### Phase 1: Understand and plan
1. Inspect the repository and available tools.
2. Identify the smallest viable product.
3. Define the primary user journey.
4. Propose the navigation and key screens.
5. Define the data model and relationships.
6. Recommend the technical stack.
7. Identify security, privacy, and data-loss risks.

Create or update:
- `CLAUDE.md`: Instructions for working on the project.
- `PROJECT.md`: Product vision and MVP scope.
- `ARCHITECTURE.md`: Technical architecture.
- `DECISIONS.md`: Important decisions and their reasoning.
- `IMPLEMENTATION_PLAN.md`: Ordered implementation tasks.

Present the proposed plan before making major architectural commitments.

### Phase 2: Design the UX
Define the information hierarchy, navigation, core interactions, and visual direction.

Build the main screen and one representative client workspace first. Make sure the design feels coherent before expanding it.

Use real interactions and realistic sample data, not static mockups pretending to be a working application.

### Phase 3: Build the MVP
Implement small, complete features in priority order.

For each feature:
1. Understand the requirement.
2. Inspect the existing code.
3. Plan the smallest appropriate change.
4. Implement it.
5. Run the relevant tests and checks.
6. Run the application and verify the actual user experience.
7. Fix issues before moving on.
8. Update the documentation when necessary.

### Phase 4: Verify
Check that:
- Navigation works.
- Records can be created, viewed, edited, and archived.
- Relationships between leads, clients, and projects remain correct.
- Status changes preserve existing information.
- The next-action workflow behaves correctly.
- Forms validate inputs and report errors clearly.
- The interface works at desktop and mobile widths.
- Sensitive information is protected.
- Database changes and important operations are handled safely.

Never claim a feature is complete merely because code was generated. Verify the actual result.

## 8. MVP boundaries

For the first version, focus on:

1. A polished Today screen.
2. Lead and client management.
3. A unified pipeline.
4. Client and project workspaces.
5. Tasks, follow-ups, and next actions.
6. Basic notes and activity history.
7. A minimal project checklist.
8. Reliable data persistence.
9. Search and filtering.
10. A practical backup or export strategy.

Use sample data initially.

Defer complex AI agents, automated email sending, billing integrations, client portals, team permissions, advanced analytics, and extensive automation until the core workflow works well.

## 9. How to collaborate with me

I want to build this through an iterative vibe-coding workflow.

- Explain things in clear, simple English.
- Avoid presenting too many decisions at once.
- Make sensible recommendations instead of asking me to choose every technical detail.
- Ask questions only when the answer materially affects the product or architecture.
- Work in small, verifiable increments.
- Prefer working features over elaborate plans.
- Keep the codebase understandable and maintainable.
- Do not overwrite or remove existing work without checking its purpose.
- Never expose secrets or use real client information in sample data.
- Show me what changed and how to verify it.

## Your first task

Do not build the entire application immediately.

First inspect the repository, then produce a concise MVP proposal containing:

1. The recommended stack and why.
2. The simplest possible navigation and screen structure.
3. The initial data model.
4. The primary user journey from lead to completed project.
5. The first three implementation milestones.
6. Any important risks or decisions that need my input.

Recommend the smallest version that delivers a genuinely useful end-to-end workflow. Once we agree on the direction, begin implementing it incrementally.
```
