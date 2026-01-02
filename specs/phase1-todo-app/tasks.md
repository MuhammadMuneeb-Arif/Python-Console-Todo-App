---
description: "Task list for Phase I Python Console Todo Application"
---

# Tasks: Phase I — In-Memory Python Console Todo Application

**Input**: Design documents from `/specs/phase1-todo-app/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- **Project root**: `main.py`, `todo.py`, `ui.py`
- Paths shown below assume single project structure

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and basic structure

- [X] T001 Create project directory structure with required files
- [X] T002 [P] Create empty main.py file with basic structure
- [X] T003 [P] Create empty todo.py file with basic structure
- [X] T004 [P] Create empty ui.py file with basic structure
- [X] T005 Verify application starts with `python main.py` command

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

### Todo Data Model Implementation

- [X] T006 Define Todo class with id, title, description, status attributes in todo.py
- [X] T007 Implement Todo constructor with validation for required fields
- [X] T008 Create in-memory storage container (list/dict) for todos in todo.py
- [X] T009 Implement ID auto-increment logic for new todos
- [X] T010 Create function to initialize empty todo storage

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Basic Todo Management (Priority: P1) 🎯 MVP

**Goal**: Enable users to create, view, update, and delete todo items through a console interface

**Independent Test**: Can be fully tested by running the application and performing all CRUD operations on todos without any crashes or data corruption, delivering the core value of a todo management system.

### Todo Management Functions

- [X] T011 [P] [US1] Implement create_todo function in todo.py with validation
- [X] T012 [P] [US1] Implement list_todos function in todo.py to return all todos
- [X] T013 [P] [US1] Implement get_todo_by_id function in todo.py with error handling
- [X] T014 [P] [US1] Implement update_todo function in todo.py with validation
- [X] T015 [P] [US1] Implement delete_todo function in todo.py with error handling

### Console UI for Basic Operations

- [X] T016 [US1] Implement create_todo_ui function in ui.py for input collection
- [X] T017 [US1] Implement list_todos_ui function in ui.py for displaying todos
- [X] T018 [US1] Implement view_todo_ui function in ui.py for single todo display
- [X] T019 [US1] Implement update_todo_ui function in ui.py for todo updates
- [X] T020 [US1] Implement delete_todo_ui function in ui.py for todo deletion

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Console Navigation (Priority: P2)

**Goal**: Provide users with a clear menu system to navigate the application

**Independent Test**: Can be tested by starting the application and verifying that the menu is displayed clearly and all options work as expected.

### Menu System Implementation

- [X] T021 [US2] Implement display_main_menu function in ui.py
- [X] T022 [US2] Implement get_user_choice function in ui.py with input validation
- [X] T023 [US2] Implement clear_screen or separator functions in ui.py for better UX
- [X] T024 [US2] Implement format_todo_display function in ui.py for consistent output
- [X] T025 [US2] Integrate menu system with main.py control flow

### Navigation Flow

- [X] T026 [US2] Update main.py to implement main application loop
- [X] T027 [US2] Implement option routing from menu to appropriate functions
- [X] T028 [US2] Implement graceful exit functionality in main.py
- [X] T029 [US2] Add clear prompts and instructions in ui.py functions

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Error Handling (Priority: P3)

**Goal**: Handle invalid inputs gracefully to prevent application crashes

**Independent Test**: Can be tested by entering invalid inputs and verifying that the application handles them gracefully without crashing.

### Input Validation

- [X] T030 [US3] Add input validation for todo titles (non-empty) in todo.py
- [X] T031 [US3] Add input validation for todo status (pending/completed only) in todo.py
- [X] T032 [US3] Add validation for non-existent todo IDs in all relevant functions
- [X] T033 [US3] Implement error messages for invalid menu selections in ui.py
- [X] T034 [US3] Add validation for numeric inputs where appropriate

### Error Handling & Recovery

- [X] T035 [US3] Implement try-catch blocks for potential error scenarios
- [X] T036 [US3] Add helpful error messages to ui.py functions
- [X] T037 [US3] Ensure application never crashes due to user input
- [X] T038 [US3] Implement validation for all user input in ui.py
- [X] T039 [US3] Add validation to prevent empty titles in create and update operations

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Integration & Final Control Flow

**Goal**: Connect all components into a cohesive application

- [X] T040 Integrate all UI functions with main application loop in main.py
- [X] T041 Implement complete menu-driven control flow in main.py
- [X] T042 Ensure proper data flow between ui.py, todo.py, and main.py
- [X] T043 Test complete application flow from start to exit
- [X] T044 Verify all CRUD operations work through the console interface

---

## Phase 7: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T045 [P] Add minimal inline comments where intent is unclear in all files
- [X] T046 [P] Ensure consistent naming conventions across all files
- [X] T047 [P] Format output for better readability in console
- [X] T048 [P] Remove any unused code or imports
- [X] T049 [P] Verify application meets all functional requirements from spec
- [X] T050 Manual testing of all functionality to confirm acceptance criteria

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Integration (Phase 6)**: Depends on all user stories being complete
- **Polish (Phase 7)**: Depends on all desired user stories and integration being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models before services
- Services before UI components
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel by different components
- All functions within a user story marked [P] can run in parallel
- Different user stories can be worked on in parallel by focusing on different components

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1 functions (T011-T015)
   - Developer B: User Story 1 UI (T016-T020)
   - Developer C: User Story 2 (T021-T029)
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files or components, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence