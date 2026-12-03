"""OpenSpec SDD (Spec-Driven Development) Adapter for Molavi Agentic OS."""

from pathlib import Path
from typing import Dict, Any, List, Optional
import re
from .base import PlatformAdapter
from ..core.agent import AgentDefinition
from ..core.skill import SkillDefinition
from ..core.team import TeamDefinition


class OpenSpecAdapter(PlatformAdapter):
    """Adapter for interacting with OpenSpec specifications and changes."""

    def __init__(self, root_dir: Optional[str | Path] = None):
        self.root_dir = Path(root_dir) if root_dir else Path.cwd()

    @property
    def platform_name(self) -> str:
        return "openspec"

    def export_agent(self, agent: AgentDefinition) -> str:
        """Export agent definition formatted as an OpenSpec actor instructions doc."""
        return (
            f"# Agent Spec: {agent.metadata.name}\n\n"
            f"- **Role**: {agent.metadata.role}\n"
            f"- **Version**: {agent.metadata.version}\n"
            f"- **Required Skills**: {', '.join(agent.required_skills) if agent.required_skills else 'none'}\n\n"
            f"## Instructions\n\n{agent.system_instructions}\n"
        )

    def export_skill(self, skill: SkillDefinition) -> str:
        """Export skill definition as standard OpenSpec-compatible markdown skill."""
        return skill.to_markdown()

    def export_team(self, team: TeamDefinition) -> str:
        """Export team definition as an OpenSpec team contract."""
        return team.to_json()

    def find_openspec_root(self, start_path: Optional[Path] = None) -> Optional[Path]:
        """Locate the nearest openspec root directory containing openspec/config.yaml."""
        curr = Path(start_path or self.root_dir).resolve()
        for parent in [curr, *curr.parents]:
            if (parent / "openspec" / "config.yaml").is_file():
                return parent
        return None

    @staticmethod
    def _strip_archive_prefix(dir_name: str) -> str:
        """Strip YYYY-MM-DD- prefix from archived OpenSpec change directories."""
        return re.sub(r"^\d{4}-\d{2}-\d{2}-", "", dir_name)

    def _resolve_change_dir(
        self, change_name: str, base: Path
    ) -> tuple[Optional[Path], bool]:
        """Resolve an active or archived OpenSpec change directory."""
        changes_dir = base / "openspec" / "changes"
        active_dir = changes_dir / change_name
        if active_dir.is_dir():
            return active_dir, False

        archive_dir = changes_dir / "archive"
        if archive_dir.is_dir():
            direct_archived = archive_dir / change_name
            if direct_archived.is_dir():
                return direct_archived, True
            for d in sorted(archive_dir.iterdir()):
                if d.is_dir() and not d.name.startswith("."):
                    if self._strip_archive_prefix(d.name) == change_name:
                        return d, True
        return None, False

    def list_changes(
        self, root_dir: Optional[str | Path] = None, include_archived: bool = False
    ) -> List[str]:
        """List active (and optionally archived) changes in the OpenSpec project."""
        base = Path(root_dir) if root_dir else (self.find_openspec_root() or self.root_dir)
        changes_dir = base / "openspec" / "changes"
        if not changes_dir.is_dir():
            return []
        changes = [
            d.name
            for d in sorted(changes_dir.iterdir())
            if d.is_dir() and d.name != "archive" and not d.name.startswith(".")
        ]
        if include_archived:
            archive_dir = changes_dir / "archive"
            if archive_dir.is_dir():
                for d in sorted(archive_dir.iterdir()):
                    if d.is_dir() and not d.name.startswith("."):
                        name = self._strip_archive_prefix(d.name)
                        if name not in changes:
                            changes.append(name)
        return changes

    def get_change(self, change_name: str, root_dir: Optional[str | Path] = None) -> Dict[str, Any]:
        """Retrieve full details, artifacts, and task statuses for an OpenSpec change."""
        base = Path(root_dir) if root_dir else (self.find_openspec_root() or self.root_dir)
        change_dir, is_archived = self._resolve_change_dir(change_name, base)

        if change_dir is None:
            raise FileNotFoundError(
                f"OpenSpec change not found: {base / 'openspec' / 'changes' / change_name}"
            )

        proposal_file = change_dir / "proposal.md"
        design_file = change_dir / "design.md"
        tasks_file = change_dir / "tasks.md"
        specs_dir = change_dir / "specs"

        tasks: List[Dict[str, Any]] = []
        if tasks_file.is_file():
            content = tasks_file.read_text(encoding="utf-8")
            for line in content.splitlines():
                match = re.match(r"^\s*-\s*\[([ xX])\]\s*(.*)$", line)
                if match:
                    done = match.group(1).lower() == "x"
                    desc = match.group(2).strip()
                    tasks.append({"description": desc, "completed": done})

        completed_tasks = sum(1 for t in tasks if t["completed"])
        total_tasks = len(tasks)

        specs_found: List[str] = []
        if specs_dir.is_dir():
            for p in specs_dir.glob("**/spec.md"):
                rel = p.relative_to(specs_dir).as_posix()
                specs_found.append(rel)

        return {
            "name": change_name,
            "path": str(change_dir),
            "archived": is_archived,
            "has_proposal": proposal_file.is_file(),
            "has_design": design_file.is_file(),
            "has_tasks": tasks_file.is_file(),
            "specs": specs_found,
            "tasks": tasks,
            "total_tasks": total_tasks,
            "completed_tasks": completed_tasks,
            "all_tasks_complete": total_tasks > 0 and (completed_tasks == total_tasks),
        }

    def validate_change(self, change_name: str, root_dir: Optional[str | Path] = None) -> Dict[str, Any]:
        """Validate an OpenSpec change for structural completeness."""
        change = self.get_change(change_name, root_dir=root_dir)
        errors: List[str] = []

        if not change["has_proposal"]:
            errors.append("Missing proposal.md")
        if not change["has_design"]:
            errors.append("Missing design.md")
        if not change["has_tasks"]:
            errors.append("Missing tasks.md")
        if not change["specs"]:
            errors.append("Missing specification delta under specs/")

        return {
            "valid": len(errors) == 0,
            "errors": errors,
            "change": change_name,
            "all_tasks_complete": change["all_tasks_complete"],
        }

    def verify_sdd_gate(
        self, change_name: str, root_dir: Optional[str | Path] = None, enforce_tasks_done: bool = False
    ) -> Dict[str, Any]:
        """Evaluate Foreman SDD verification gate for the given change."""
        val = self.validate_change(change_name, root_dir=root_dir)
        if not val["valid"]:
            return {
                "passed": False,
                "reason": f"OpenSpec structural validation failed: {', '.join(val['errors'])}",
                "details": val,
            }

        change = self.get_change(change_name, root_dir=root_dir)
        if enforce_tasks_done and not change["all_tasks_complete"]:
            pending = [t["description"] for t in change["tasks"] if not t["completed"]]
            return {
                "passed": False,
                "reason": f"Pending tasks remain ({len(pending)}/{change['total_tasks']})",
                "pending_tasks": pending,
            }

        return {
            "passed": True,
            "change_name": change_name,
            "total_tasks": change["total_tasks"],
            "completed_tasks": change["completed_tasks"],
            "all_tasks_complete": change["all_tasks_complete"],
        }
