"""
BMAD Level 1 Sprint Runner
Version: 0.1
Project Fit:
  CPMR v5 Astro + Tailwind CSS + TypeScript + Cursor + BMAD v6
 
Purpose:
  Provide a lightweight Windows-friendly execution layer for BMAD story implementation.
 
What this script does:
  1. Reads machine-readable YAML stories from docs/stories.
  2. Finds the next executable story.
  3. Updates story status from TODO to IN_PROGRESS.
  4. Generates a complete Cursor-ready Dev Agent prompt.
  5. Generates a complete Cursor-ready Analyst QA prompt.
  6. Runs story verification commands.
  7. Updates story status after verification.
  8. Supports QA failure and DONE state transitions.
 
What this script does NOT do:
  1. It does not bypass BMAD.
  2. It does not replace the Dev Agent.
  3. It does not replace the Analyst validation gate.
  4. It does not replace the Architect gate.
  5. It does not paste into Cursor automatically.
  6. It does not approve its own work.
  7. It does not deploy to production.
  8. It does not automatically call BMAD agents.
 
Supported commands:
  python automation/sprint_runner.py init-sample-story
  python automation/sprint_runner.py next
  python automation/sprint_runner.py verify
  python automation/sprint_runner.py mark-dev-complete
  python automation/sprint_runner.py mark-qa-failed
  python automation/sprint_runner.py mark-done
  python automation/sprint_runner.py status
"""
 
from __future__ import annotations
 
import argparse
import subprocess
import sys
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
 
try:
    import yaml
except ImportError:
    print("Missing dependency: PyYAML")
    print("Install it with:")
    print("pip install pyyaml")
    sys.exit(1)
 
# Repo root: parent of automation/ (stable regardless of cwd when invoking this script).
ROOT = Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
STORIES_DIR = DOCS_DIR / "stories"
AUTOMATION_DIR = ROOT / "automation"
OUT_DIR = AUTOMATION_DIR / "out"
STATE_FILE = AUTOMATION_DIR / "state.yml"
 
DEFAULT_CONTEXT_FILES = [
    "docs/00_source/CPMR_Institutional_Website_Redesign_Brief.md",
    "docs/01_planning/01_analysis.md",
    "docs/01_planning/02_prd.md",
    "docs/02_design/03_ux_blueprint.md",
    "docs/02_design/DESIGN.md",
    "docs/03_architecture/04_architecture.md",
    "docs/04_stories/05_story_map.md",
]
 
STATUS_TODO = "TODO"
STATUS_IN_PROGRESS = "IN_PROGRESS"
STATUS_DEV_COMPLETE = "DEV_COMPLETE"
STATUS_QA_FAILED = "QA_FAILED"
STATUS_DONE = "DONE"
STATUS_BLOCKED = "BLOCKED"
 
EXECUTABLE_STATUSES = [
    STATUS_QA_FAILED,
    STATUS_TODO,
    STATUS_IN_PROGRESS,
    STATUS_DEV_COMPLETE,
]
 
 
def now_stamp() -> str:
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")
 
 
def ensure_dirs() -> None:
    STORIES_DIR.mkdir(parents=True, exist_ok=True)
    OUT_DIR.mkdir(parents=True, exist_ok=True)
 
 
def read_yaml(path: Path) -> Dict[str, Any]:
    with path.open("r", encoding="utf-8") as file:
        data = yaml.safe_load(file) or {}
    if not isinstance(data, dict):
        raise ValueError(f"YAML file must contain an object at the top level: {path}")
    return data
 
 
def write_yaml(path: Path, data: Dict[str, Any]) -> None:
    with path.open("w", encoding="utf-8") as file:
        yaml.safe_dump(data, file, sort_keys=False, allow_unicode=True)
 
 
def append_log(message: str) -> None:
    ensure_dirs()
    log_path = OUT_DIR / "sprint-runner.log"
    with log_path.open("a", encoding="utf-8") as file:
        file.write(f"[{now_stamp()}] {message}\n")
 
 
def find_story_files() -> List[Path]:
    ensure_dirs()
    files = list(STORIES_DIR.glob("*.yml")) + list(STORIES_DIR.glob("*.yaml"))
    return sorted(files)
 
 
def normalize_status(value: Any) -> str:
    if value is None:
        return STATUS_TODO
    return str(value).strip().upper()
 
 
def dependencies_are_done(story: Dict[str, Any]) -> bool:
    dependencies = story.get("dependencies", [])
    if not dependencies:
        return True
 
    done_ids = set()
    for path in find_story_files():
        candidate = read_yaml(path)
        if normalize_status(candidate.get("status")) == STATUS_DONE:
            done_ids.add(str(candidate.get("id", "")).strip())
 
    for dependency in dependencies:
        if str(dependency).strip() not in done_ids:
            return False
 
    return True
 
 
def find_next_story() -> Optional[Path]:
    story_files = find_story_files()
 
    for target_status in EXECUTABLE_STATUSES:
        for path in story_files:
            story = read_yaml(path)
            status = normalize_status(story.get("status", STATUS_TODO))
            if status == target_status and dependencies_are_done(story):
                return path
 
    return None
 
 
def load_context_file(relative_path: str) -> str:
    path = ROOT / relative_path
    if not path.exists():
        return (
            f"\n\n## {relative_path}\n"
            "FILE NOT FOUND. Stop if this file is required for the selected story.\n"
        )
 
    content = path.read_text(encoding="utf-8", errors="ignore")
    return f"\n\n## {relative_path}\n{content}\n"
 
 
def format_list(items: Any) -> str:
    if not items:
        return "- None specified"
    if isinstance(items, str):
        return items
    if isinstance(items, list):
        return "\n".join(f"- {item}" for item in items)
    return str(items)
 
 
def require_story_fields(story: Dict[str, Any], story_path: Path) -> None:
    required = [
        "id",
        "epic",
        "title",
        "status",
        "user_story",
        "acceptance_criteria",
        "tasks",
        "execution",
        "qa_checklist",
    ]
 
    missing = [field for field in required if field not in story]
    if missing:
        missing_text = ", ".join(missing)
        raise ValueError(f"Story file {story_path} is missing required fields: {missing_text}")
 
    execution = story.get("execution", {})
    if not isinstance(execution, dict):
        raise ValueError(f"Story file {story_path} has invalid execution section.")
 
    for field in ["files_allowed", "files_forbidden", "verification_commands"]:
        if field not in execution:
            raise ValueError(f"Story file {story_path} is missing execution.{field}")
 
 
def build_dev_prompt(story_path: Path) -> str:
    story = read_yaml(story_path)
    require_story_fields(story, story_path)
 
    context_files = story.get("context_files") or DEFAULT_CONTEXT_FILES
    context_text = "".join(load_context_file(str(path)) for path in context_files)
 
    execution = story.get("execution", {})
    files_allowed = execution.get("files_allowed", [])
    files_forbidden = execution.get("files_forbidden", [])
    verification_commands = execution.get("verification_commands", [])
 
    prompt = f"""# BMAD DEV AGENT EXECUTION PROMPT
 
You are the BMAD Developer Agent for the CPMR v5 Astro rebuild.
 
You are working inside Cursor IDE.
 
You must implement exactly ONE story.
 
Do not implement future stories.
Do not modify files outside the allowed scope unless absolutely required.
If a required change falls outside the allowed scope, stop and explain the reason before editing.
Do not mark the story DONE.
Do not self-approve QA.
Do not bypass Analyst validation.
Do not bypass Architect validation when required.
 
---
 
# STORY FILE
 
{story_path.as_posix()}
 
---
 
# STORY METADATA
 
Story ID: {story.get("id")}
Epic: {story.get("epic")}
Title: {story.get("title")}
Current Status: {story.get("status")}
 
---
 
# USER STORY
 
{story.get("user_story")}
 
---
 
# ACCEPTANCE CRITERIA
 
{format_list(story.get("acceptance_criteria"))}
 
---
 
# IMPLEMENTATION TASKS
 
{format_list(story.get("tasks"))}
 
---
 
# DEPENDENCIES
 
{format_list(story.get("dependencies", []))}
 
---
 
# FILES ALLOWED
 
{format_list(files_allowed)}
 
---
 
# FILES FORBIDDEN
 
{format_list(files_forbidden)}
 
---
 
# VERIFICATION COMMANDS THAT MUST PASS
 
{format_list(verification_commands)}
 
---
 
# QA CHECKLIST AWARENESS
 
{format_list(story.get("qa_checklist"))}
 
---
 
# AUTHORITATIVE CONTEXT
 
{context_text}
 
---
 
# STRICT EXECUTION RULES
 
1. Implement only this story.
2. Do not implement any other story.
3. Do not change product scope.
4. Do not modify forbidden files.
5. Do not add dependencies unless the architecture explicitly permits them.
6. Preserve Astro static output compatibility.
7. Do not introduce SSR-only behavior.
8. Do not invent UI styles outside DESIGN.md.
9. Do not hardcode department pages.
10. Do not remove existing working features unless required by this story.
11. Do not mark the story DONE.
12. Do not self-approve acceptance validation.
13. Keep the implementation minimal, production-grade, and aligned with the architecture.
14. Stop if authoritative documents conflict.
15. Stop if the implementation requires a decision not covered by PRD, UX, DESIGN.md, or Architecture.
 
---
 
# REQUIRED OUTPUT AFTER IMPLEMENTATION
 
Return the following sections:
 
1. Story implemented: Yes or No
2. Files changed
3. Acceptance criteria coverage
4. Verification commands to run
5. Risks or unresolved issues
6. Recommended next step
 
Begin implementation now.
"""
    return prompt
 
 
def build_qa_prompt(story_path: Path) -> str:
    story = read_yaml(story_path)
    require_story_fields(story, story_path)
 
    context_files = story.get("context_files") or DEFAULT_CONTEXT_FILES
    context_text = "".join(load_context_file(str(path)) for path in context_files)
 
    prompt = f"""# BMAD ANALYST ACCEPTANCE VALIDATION PROMPT
 
You are the BMAD Analyst performing the CPMR v5 acceptance validation gate.
 
You are validating exactly ONE implemented story.
 
Do not approve the story unless every acceptance criterion is satisfied.
Do not invent requirements.
Do not validate future stories.
Do not ignore forbidden file changes.
Do not skip DESIGN.md alignment.
 
---
 
# STORY FILE
 
{story_path.as_posix()}
 
---
 
# STORY METADATA
 
Story ID: {story.get("id")}
Epic: {story.get("epic")}
Title: {story.get("title")}
Current Status: {story.get("status")}
 
---
 
# USER STORY
 
{story.get("user_story")}
 
---
 
# ACCEPTANCE CRITERIA
 
{format_list(story.get("acceptance_criteria"))}
 
---
 
# QA CHECKLIST
 
{format_list(story.get("qa_checklist"))}
 
---
 
# FILES ALLOWED
 
{format_list(story.get("execution", {}).get("files_allowed", []))}
 
---
 
# FILES FORBIDDEN
 
{format_list(story.get("execution", {}).get("files_forbidden", []))}
 
---
 
# VERIFICATION COMMANDS
 
{format_list(story.get("execution", {}).get("verification_commands", []))}
 
---
 
# AUTHORITATIVE CONTEXT
 
{context_text}
 
---
 
# VALIDATION TASK
 
Inspect the current implementation against the selected story.
 
You must check:
 
1. Every acceptance criterion.
2. Every QA checklist item.
3. Whether forbidden files were changed.
4. Whether implementation follows DESIGN.md.
5. Whether implementation follows architecture.
6. Whether static build compatibility is preserved.
7. Whether accessibility expectations are satisfied.
8. Whether responsive behavior is acceptable.
9. Whether raw metadata, placeholder text, or broken content is visible.
10. Whether secrets or sensitive values were committed.
11. Whether the implementation leaked into future story scope.
12. Whether Architect validation is required.
 
---
 
# REQUIRED OUTPUT FORMAT
 
Analyst Validation Result: PASS or FAIL
 
Acceptance Criteria Table:
- Criterion
- Status
- Evidence
- Notes
 
Blocking Defects:
- List blocking defects or write None.
 
Non-Blocking Observations:
- List observations or write None.
 
Forbidden File Review:
- PASS or FAIL
- Evidence
 
DESIGN.md Review:
- PASS or FAIL
- Evidence
 
Architecture Review:
- PASS or FAIL
- Evidence
 
Static Build Compatibility:
- PASS or FAIL
- Evidence
 
Architect Gate Required:
- Yes or No
- Reason
 
Recommendation:
- Proceed to Architect gate
- Return to Dev
- Mark DONE
 
If FAIL:
Provide only the defects that the Developer Agent must fix.
"""
    return prompt
 
 
def save_active_story(story_path: Path) -> None:
    state = {
        "active_story": story_path.relative_to(ROOT).as_posix(),
        "updated_at": now_stamp(),
    }
    write_yaml(STATE_FILE, state)
 
 
def get_active_story_path() -> Optional[Path]:
    if STATE_FILE.exists():
        state = read_yaml(STATE_FILE)
        active = state.get("active_story")
        if active:
            path = ROOT / active
            if path.exists():
                return path
 
    return find_next_story()
 
 
def set_story_status(story_path: Path, status: str) -> None:
    story = read_yaml(story_path)
    story["status"] = status
    story["last_updated"] = now_stamp()
    write_yaml(story_path, story)
    append_log(f"{story.get('id', story_path.name)} status changed to {status}")
    print(f"Updated {story_path} to status: {status}")
 
 
def cmd_init_sample_story() -> None:
    ensure_dirs()
    sample_path = STORIES_DIR / "E2-S01-site-header.yml"
 
    if sample_path.exists():
        print(f"Sample story already exists: {sample_path}")
        return
 
    sample_story = {
        "id": "E2-S01",
        "epic": "E2",
        "title": "Site Header and Utility Navigation",
        "status": STATUS_TODO,
        "user_story": (
            "As a CPMR website visitor, I want a responsive institutional header "
            "so that I can navigate major site sections easily."
        ),
        "acceptance_criteria": [
            "Utility navigation exists.",
            "Main navigation exists.",
            "Mobile navigation works.",
            "Header follows DESIGN.md.",
            "Header is responsive on mobile, tablet, and desktop.",
            "No console errors exist.",
        ],
        "tasks": [
            "Create or update SiteHeader component.",
            "Create or update UtilityNavigation component.",
            "Create or update MobileNavigation component.",
            "Integrate navigation into the active Astro layout.",
            "Ensure header uses DESIGN.md tokens and component rules.",
        ],
        "dependencies": [],
        "context_files": [
            "docs/01_planning/02_prd.md",
            "docs/02_design/03_ux_blueprint.md",
            "docs/02_design/DESIGN.md",
            "docs/03_architecture/04_architecture.md",
            "docs/04_stories/05_story_map.md",
        ],
        "execution": {
            "files_allowed": [
                "src/components/layout/**",
                "src/components/common/**",
                "src/layouts/**",
                "src/styles/**",
            ],
            "files_forbidden": [
                "src/content/**",
                "public/documents/**",
                "astro.config.mjs",
                "package.json",
            ],
            "verification_commands": [
                "npm run build",
            ],
        },
        "qa_checklist": [
            "Header follows DESIGN.md.",
            "Utility navigation is visible where required.",
            "Main navigation is visible on desktop.",
            "Mobile navigation opens and closes correctly.",
            "Keyboard navigation is possible.",
            "No forbidden files were changed.",
            "Static build passes.",
        ],
    }
 
    write_yaml(sample_path, sample_story)
    print(f"Created sample story: {sample_path}")
    append_log(f"Created sample story {sample_path}")
 
 
def cmd_next() -> None:
    ensure_dirs()
 
    story_path = find_next_story()
 
    if not story_path:
        print("No executable story found.")
        print("Check that docs/stories contains YAML stories with status TODO or QA_FAILED.")
        return
 
    story = read_yaml(story_path)
    require_story_fields(story, story_path)
 
    status = normalize_status(story.get("status"))
 
    if status == STATUS_TODO:
        set_story_status(story_path, STATUS_IN_PROGRESS)
    elif status == STATUS_QA_FAILED:
        set_story_status(story_path, STATUS_IN_PROGRESS)
 
    save_active_story(story_path)
 
    dev_prompt = build_dev_prompt(story_path)
    qa_prompt = build_qa_prompt(story_path)
 
    dev_prompt_path = OUT_DIR / "current_dev_prompt.md"
    qa_prompt_path = OUT_DIR / "current_qa_prompt.md"
 
    dev_prompt_path.write_text(dev_prompt, encoding="utf-8")
    qa_prompt_path.write_text(qa_prompt, encoding="utf-8")
 
    updated_story = read_yaml(story_path)
 
    print("Next story selected:")
    print(f"  File: {story_path}")
    print(f"  ID: {updated_story.get('id')}")
    print(f"  Title: {updated_story.get('title')}")
    print(f"  Status: {updated_story.get('status')}")
    print("")
    print("Generated prompts:")
    print(f"  {dev_prompt_path}")
    print(f"  {qa_prompt_path}")
    print("")
    print("Next action:")
    print("  1. Open automation/out/current_dev_prompt.md")
    print("  2. Activate /bmad-agent-dev in a fresh Cursor chat")
    print("  3. Paste the generated Dev prompt")
    print("  4. Let Dev implement the story")
    print("  5. Run: python automation/sprint_runner.py verify")
 
 
def cmd_verify() -> None:
    story_path = get_active_story_path()
 
    if not story_path:
        print("No active story found.")
        return
 
    story = read_yaml(story_path)
    require_story_fields(story, story_path)
 
    commands = story.get("execution", {}).get("verification_commands", [])
 
    if not commands:
        print("No verification commands defined for this story.")
        print("Add execution.verification_commands to the YAML story.")
        return
 
    print(f"Running verification for: {story.get('id')} - {story.get('title')}")
    print(f"Story file: {story_path}")
    print("")
 
    failed = False
    failed_command = None
 
    for command in commands:
        print(f"> {command}")
        append_log(f"Running verification command for {story.get('id')}: {command}")
 
        result = subprocess.run(command, shell=True, cwd=ROOT)
 
        if result.returncode != 0:
            failed = True
            failed_command = command
            append_log(f"Verification failed for {story.get('id')}: {command}")
            print("")
            print(f"FAILED: {command}")
            break
 
        print(f"PASSED: {command}")
        print("")
 
    if failed:
        print("Verification failed.")
        print("")
        print("Next action:")
        print("  1. Copy the first blocking error from the terminal output.")
        print("  2. Open a fresh Cursor chat.")
        print("  3. Activate /bmad-agent-dev.")
        print("  4. Paste the error and instruct Dev to fix only that failure.")
        print("  5. Re-run: python automation/sprint_runner.py verify")
        return
 
    print("All verification commands passed.")
    set_story_status(story_path, STATUS_DEV_COMPLETE)
 
    print("")
    print("Next action:")
    print("  1. Open automation/out/current_qa_prompt.md")
    print("  2. Activate /bmad-agent-analyst in a fresh Cursor chat")
    print("  3. Paste the generated QA prompt")
    print("  4. Wait for Analyst PASS or FAIL")
 
 
def cmd_mark_dev_complete() -> None:
    story_path = get_active_story_path()
 
    if not story_path:
        print("No active story found.")
        return
 
    set_story_status(story_path, STATUS_DEV_COMPLETE)
 
 
def cmd_mark_qa_failed() -> None:
    story_path = get_active_story_path()
 
    if not story_path:
        print("No active story found.")
        return
 
    set_story_status(story_path, STATUS_QA_FAILED)
 
    print("Story marked QA_FAILED.")
    print("Next action:")
    print("  1. Copy Analyst defects.")
    print("  2. Open fresh Dev chat.")
    print("  3. Ask Dev to fix only the listed defects.")
    print("  4. Run verification again.")
 
 
def cmd_mark_done() -> None:
    story_path = get_active_story_path()
 
    if not story_path:
        print("No active story found.")
        return
 
    set_story_status(story_path, STATUS_DONE)
 
    print("Story completed.")
    print("")
    print("Next action:")
    print("  1. Commit the completed story.")
    print("  2. Push the branch.")
    print("  3. Run next story with: python automation/sprint_runner.py next")
 
 
def cmd_status() -> None:
    ensure_dirs()
 
    story_files = find_story_files()
 
    if not story_files:
        print("No story files found in docs/stories.")
        return
 
    print("BMAD Level 1 Sprint Runner Story Status")
    print("---------------------------------------")
 
    for path in story_files:
        story = read_yaml(path)
        print(f"{story.get('id', path.name)} | {normalize_status(story.get('status'))} | {story.get('title', '')}")
 
    if STATE_FILE.exists():
        state = read_yaml(STATE_FILE)
        print("")
        print(f"Active story: {state.get('active_story')}")
        print(f"Updated at: {state.get('updated_at')}")
 
 
def main() -> None:
    parser = argparse.ArgumentParser(description="BMAD Level 1 Sprint Runner")
    parser.add_argument(
        "command",
        choices=[
            "init-sample-story",
            "next",
            "verify",
            "mark-dev-complete",
            "mark-qa-failed",
            "mark-done",
            "status",
        ],
    )
 
    args = parser.parse_args()
 
    try:
        if args.command == "init-sample-story":
            cmd_init_sample_story()
        elif args.command == "next":
            cmd_next()
        elif args.command == "verify":
            cmd_verify()
        elif args.command == "mark-dev-complete":
            cmd_mark_dev_complete()
        elif args.command == "mark-qa-failed":
            cmd_mark_qa_failed()
        elif args.command == "mark-done":
            cmd_mark_done()
        elif args.command == "status":
            cmd_status()
    except Exception as error:
        print("")
        print("SPRINT RUNNER ERROR")
        print("-------------------")
        print(str(error))
        print("")
        print("Do not continue until this error is fixed.")
        append_log(f"ERROR: {error}")
        sys.exit(1)
 
 
if __name__ == "__main__":
    main()
 
