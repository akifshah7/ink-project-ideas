"""Render the two pipeline handoff formats from the same card."""

import json
import tempfile
from pathlib import Path, PurePosixPath

from .catalog import card_paths, read_card, require_text


def json_text(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def check_runtime(runtime, required, optional):
    if not isinstance(runtime, dict):
        raise ValueError("runtime must be a JSON object")
    extra = runtime.keys() - required - optional
    if extra:
        raise ValueError(f"unsupported runtime fields: {', '.join(sorted(extra))}")
    missing = required - runtime.keys()
    if missing:
        raise ValueError(f"missing runtime fields: {', '.join(sorted(missing))}")


def ink_roadmap(card, runtime):
    if runtime is not None:
        required = {"server", "chat_user", "folder", "local"}
        optional = {"chat_prefix", "model", "writer_model", "min_turns", "max_turns",
                    "default_wrap", "start_tree"}
        check_runtime(runtime, required, optional)
        require_text(runtime, *sorted(runtime.keys() - {"min_turns", "max_turns"}))
        if not PurePosixPath(runtime["folder"]).is_absolute():
            raise ValueError("folder must be the absolute VM project path")
    roadmap = {
        # the card's short name when it has one: the program's own command name, so the project and the
        # program are called the same thing in every message (the id stays as "idea")
        "project": card.get("name") or card["id"],
        **({"idea": card["id"]} if card.get("name") else {}),
        "about": card["about"],
        "persona": card["persona"],
        "empty": card["stack"]["starter"],
        "marker": card["stack"]["marker"],
        "total": len(card["milestones"]),
        "min_turns": 4,
        "max_turns": 10,
        "default_wrap": "run the offline checks, fix any failures, and summarize the result",
        "upload": False,
        "push": False,
        **(runtime or {}),
    }
    minimum, maximum = roadmap["min_turns"], roadmap["max_turns"]
    if type(minimum) is not int or type(maximum) is not int or not 1 <= minimum <= maximum:
        raise ValueError("turn limits must be positive integers in ascending order")
    roadmap["trajectories"] = []
    for number, milestone in enumerate(card["milestones"], 1):
        goals = milestone["intent"]
        followups = milestone.get("followups", [])
        if followups:
            goals += "\nPossible follow-ups, only when their conditions are met:"
            goals += "".join(
                f"\n- {turn['when']} — {turn['intent']}" for turn in followups[:6]
            )
        roadmap["trajectories"].append({
            "theme": milestone["theme"],
            "goals": goals,
            # the first message of a project has to say what is being built: a writer told only to
            # make one concrete request leaves the product out and opens with the first small piece
            "style": (
                "This is the first session of the project. Start by saying in two or three "
                "sentences what the product is: what it does, its name and the language it is "
                "written in. Do not describe yourself or your work. Then go straight to the "
                "first request; this is not a planning-only session. After that, make one "
                "concrete request at a time and base follow-ups on what was actually observed."
                if number == 1 else
                f"This is a {milestone['kind']} session. Make one concrete request at a time "
                "and base follow-ups on what was actually observed."
            ),
        })
    return roadmap


def greenfield_entry(card, runtime):
    required = {"project", "model", "machine", "folder", "ses_prefix"}
    optional = {"seed", "prompt_engine"}
    check_runtime(runtime, required, optional)
    require_text(runtime, *sorted(runtime.keys() - {"seed"}))
    if runtime.get("seed") is not None and type(runtime["seed"]) is not int:
        raise ValueError("seed must be an integer or null")
    return {
        runtime["project"]: {
            "idea": card["id"],
            "model": runtime["model"],
            "machine": runtime["machine"],
            "sessions": len(card["milestones"]),
            "folder": runtime["folder"],
            "ses_prefix": runtime["ses_prefix"],
            "seed": runtime.get("seed"),
            "prompt_engine": runtime.get("prompt_engine", "driver"),
            "persona_hints": {"role": card["persona"]},
        }
    }


def yaml_snippet(entry):
    # JSON strings and scalars are valid YAML values. Quote the user-supplied map key too.
    project, fields = next(iter(entry.items()))
    lines = [f"{json.dumps(project)}:"]
    for key, value in fields.items():
        lines.append(f"  {key}: {json.dumps(value, ensure_ascii=False)}")
    return "\n".join(lines) + "\n"


def table_cell(value):
    return value.replace("|", "\\|").replace("\n", " ")


def greenfield_idea(card):
    stack = card["stack"]
    lines = [
        f"# {card['id']} — {card['title']}", "", "## Persona", "", card["persona"], "",
        "## Stack", "", f"- Language: {stack['language']}",
        f"- Build: {stack['build']}", f"- Test: {stack['test']}",
        f"- Marker: {stack['marker']}", f"- Starter: {stack['starter']}",
    ]
    if stack.get("dependencies"):
        lines.extend(["", "Proposed dependencies by session"])
        for session, dependencies in stack["dependencies"].items():
            lines.append(f"- S{session}: {', '.join(dependencies)}")
    lines.extend([
        "", "## Product thinking", "", card["about"], "", "## Roadmap", "",
        "| # | Session theme (product move) | Turn-1 intent | Hidden checks / traps | Fixtures | Candidate turns | Deps before this session |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ])
    for number, milestone in enumerate(card["milestones"], 1):
        dependencies = stack.get("dependencies", {}).get(str(number), [])
        columns = [
            str(number), f"**{milestone['theme']}** ({milestone['kind']})",
            milestone["intent"], milestone["check"], milestone["fixtures"],
            f"See S{number}" if milestone.get("followups") else "From observed results",
            ", ".join(dependencies) or "None new",
        ]
        lines.append("| " + " | ".join(map(table_cell, columns)) + " |")
    lines.extend(["", "## Session plans", ""])
    for number, milestone in enumerate(card["milestones"], 1):
        lines.extend([
            f"### S{number} — {milestone['theme']} ({milestone['kind']})", "",
            f"**Turn-1 intent:** {milestone['intent']}", "",
            f"**Fixtures:** {milestone['fixtures']}", "",
            f"**Hidden checks:** {milestone['check']}", "",
        ])
        turns = milestone.get("followups", [])
        if turns:
            lines.extend([
                "Candidate turns", "",
                "| When | Intent | Check |", "| --- | --- | --- |",
            ])
            for turn in turns:
                cells = [turn["when"], turn["intent"], turn["check"]]
                lines.append("| " + " | ".join(map(table_cell, cells)) + " |")
            lines.append("")
    lines.extend([f"[Source idea]({card['source']})", ""])
    return "\n".join(lines)


def asset_manifest(card):
    lines = [
        f"# {card['id']} fixture plan", "",
        "Generate or stage these samples before the corresponding session. Store the generator and",
        "license details in the pipeline's asset manifest. Keep expected results with the checker.", "",
        "| Session | Proposed samples |", "| --- | --- |",
    ]
    for number, milestone in enumerate(card["milestones"], 1):
        lines.append(f"| {number} | {table_cell(milestone['fixtures'])} |")
    return "\n".join(lines) + "\n"


def render_export(card, target, runtime):
    slug = card["id"]
    validation = {
        "idea": slug,
        "starter": card["stack"],
        "sessions": [
            {"n": number, "fixtures": milestone["fixtures"], "expected": milestone["check"]}
            for number, milestone in enumerate(card["milestones"], 1)
        ],
    }
    files = {f"validation/{slug}.json": json_text(validation)}
    if target == "ink":
        files[f"roadmap-{slug}.json"] = json_text(ink_roadmap(card, runtime))
    else:
        files[f"ideas/{slug}.md"] = greenfield_idea(card)
        files[f"assets/{slug}/ASSETS.md"] = asset_manifest(card)
        if runtime is not None:
            files["project-entry.yaml"] = yaml_snippet(greenfield_entry(card, runtime))
    return files


def write_export(output, files):
    if output.exists() or output.is_symlink():
        raise FileExistsError(f"export directory already exists: {output}")
    output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".idea-export-", dir=output.parent) as temp:
        staged = Path(temp) / "export"
        staged.mkdir()
        for relative, text in files.items():
            path = staged / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        staged.rename(output)


def accepted_inputs(catalog):
    """Render the published input layout for accepted plans."""
    files = {}
    for status, path in card_paths(catalog).values():
        if status != "accept":
            continue
        card = read_card(path)
        for target in ("ink", "greenfield"):
            for relative, content in render_export(card, target, None).items():
                output = relative if relative.startswith("validation/") else f"{target}/{relative}"
                files[output] = content
    return files
