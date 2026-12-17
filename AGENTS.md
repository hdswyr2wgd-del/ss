# Agent Instructions - Spec-Driven Development (SDD)

This repository uses Spec-Driven Development. Every Ticket that changes code follows the workflow below. The specification, plan and task list are required deliverables and must be committed on the same branch as the code. Keep them concise for small changes, but do not skip them.

## Artifacts

For each Ticket, use the Ticket's short name (`DSH_SUPERAGENT_NAME`) as `<ticket>` and create:

- `specs/<ticket>/spec.md` - WHAT and WHY: problem, goals, non-goals, requirements, acceptance criteria, edge cases and open questions.
- `specs/<ticket>/plan.md` - HOW: approach, alternatives, affected files and interfaces, test strategy, risks and verification commands.
- `specs/<ticket>/tasks.md` - the ordered implementation and verification record.

Start from the matching file in `specs/_template/`. Never edit the templates for a Ticket and never reuse another Ticket's artifacts.

## Required workflow

### 1. Specify first

Before editing production code, write `spec.md`. For a bug, include reproduction steps and the current versus expected behavior. Write acceptance criteria as observable, testable statements with stable IDs (`AC-1`, `AC-2`, ...). State non-goals explicitly. If a blocking ambiguity remains, ask one concrete question through the normal Ticket report instead of guessing. Record non-blocking decisions in the plan.

### 2. Plan before editing

Write `plan.md` against the current specification. Describe the chosen design and why, affected modules and files, interface or data changes, compatibility concerns, risks, and the test strategy. Map every acceptance criterion to a concrete automated test or verification command.

### 3. Break down the work

Write `tasks.md`. Every task must reference at least one acceptance criterion and include a verifiable completion condition. Keep tasks small and ordered. Tasks start unchecked.

### 4. Implement within the specification

Only after `spec.md`, `plan.md` and `tasks.md` exist may production code be edited. Implement only the specified scope. Do not add unrelated refactors, features or formatting churn. Follow the repository's existing coding conventions and conventions of the language being changed. Do not mark a task complete until its verification has actually passed.

### 5. Verify and record evidence

Run the relevant tests, type checks, linters and build. Record the actual commands and results in `tasks.md`, and map each acceptance criterion to the evidence that proves it. If a check could not be run, say so explicitly and do not claim that it passed. Add or update tests for changed behavior. For a bug fix, include a regression test when feasible.

### 6. Deliver complete, traceable work

The pull request description must link the three SDD artifacts and summarize verification evidence. Keep the files in sync with the code in the same commits or branch. If requirements or design change during implementation, update `spec.md`, then `plan.md` and `tasks.md`, before changing code. Mark incomplete work as a draft and list unmet acceptance criteria. A requirement may not be dropped silently.

### 7. Keep it lightweight

A small change may use a few lines per section, but all three artifacts and all acceptance criteria are still required. Large features may add diagrams, contracts and extra supporting documents under the same Ticket directory.
