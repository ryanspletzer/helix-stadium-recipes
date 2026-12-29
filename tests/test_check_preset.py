"""The recipe validator: model names, Powercab coupling, and the snapshot matrix."""

from __future__ import annotations

from pathlib import Path
from types import ModuleType

NAMES = {"Brit Plexi", "4x12 Greenback 25", "Minotaur", "Transistor Tape"}

RECIPE = """---
name: Test
amp: Brit Plexi
cab: 4x12 Greenback 25
snapshots:
  - Rhythm
  - Lead
powercab_mode: frfr
helix_cab: on
status: draft
---

# Test

## Signal chain

```mermaid
flowchart LR
    n1["1 · Drive<br/>Minotaur"]
```

| # | Block | Model | Key params | Path | Notes |
|---|-------|-------|-----------|------|-------|
| 1 | Drive | `Minotaur` | Gain 4.0; off by default | 1A | boost |
| 2 | Amp | `Brit Plexi` | Drive 9.5 | 1A | |
| 3 | Cab | `4x12 Greenback 25` | Mic 57 Dynamic | 1A | |
| 4 | Delay | `Transistor Tape` | Mix 12% | 1A | |

## Snapshots

### Snapshot matrix

| Block / parameter | Rhythm | Lead |
|---|---|---|
| `Minotaur` | off | **ON** |
| `Transistor Tape` Mix | 12% | ~25% |

## Controllers / expression

## Dial-in notes

## Powercab setup

## References / sources
"""


def run(check_preset: ModuleType, tmp_path: Path, text: str) -> tuple[list[str], list[str]]:
    path = tmp_path / "recipe.md"
    path.write_text(text)
    return check_preset.check(path, NAMES)


def test_valid_recipe_is_clean(check_preset: ModuleType, tmp_path: Path) -> None:
    assert run(check_preset, tmp_path, RECIPE) == ([], [])


def test_unknown_model_is_an_error(check_preset: ModuleType, tmp_path: Path) -> None:
    errors, _ = run(
        check_preset, tmp_path, RECIPE.replace("`Minotaur` | Gain", "`Minotaurus` | Gain")
    )
    assert any("unknown model name `Minotaurus`" in e for e in errors)


def test_model_after_a_code_fence_is_still_checked(
    check_preset: ModuleType, tmp_path: Path
) -> None:
    # Regression: a ``` fence once unbalanced the backtick pairing for the rest of the file.
    errors, _ = run(
        check_preset, tmp_path, RECIPE.replace("`Transistor Tape` | Mix", "`Tape Thing` | Mix")
    )
    assert any("unknown model name `Tape Thing`" in e for e in errors)


def test_speaker_mode_with_cab_on_is_double_cab(check_preset: ModuleType, tmp_path: Path) -> None:
    errors, _ = run(
        check_preset,
        tmp_path,
        RECIPE.replace("powercab_mode: frfr", "powercab_mode: speaker-model"),
    )
    assert any("double-cab" in e for e in errors)


def test_frfr_needs_the_cab_on(check_preset: ModuleType, tmp_path: Path) -> None:
    errors, _ = run(check_preset, tmp_path, RECIPE.replace("helix_cab: on", "helix_cab: off"))
    assert any("needs helix_cab on" in e for e in errors)


def test_matrix_columns_must_match_frontmatter(check_preset: ModuleType, tmp_path: Path) -> None:
    errors, _ = run(check_preset, tmp_path, RECIPE.replace("  - Lead\n", "  - Solo\n"))
    assert any("snapshot matrix columns" in e for e in errors)


def test_matrix_row_must_name_a_chain_model(check_preset: ModuleType, tmp_path: Path) -> None:
    text = RECIPE.replace("| `Minotaur` | off | **ON** |", "| `Kinky Boost` | off | **ON** |")
    errors, _ = run(check_preset, tmp_path, text)
    assert any("`Kinky Boost` is not a model in the signal chain" in e for e in errors)


def test_bypass_row_rejects_other_cells(check_preset: ModuleType, tmp_path: Path) -> None:
    errors, _ = run(check_preset, tmp_path, RECIPE.replace("| off | **ON** |", "| loud | **ON** |"))
    assert any("non-bypass cells: ['loud']" in e for e in errors)


def test_missing_matrix_and_section_are_warnings(check_preset: ModuleType, tmp_path: Path) -> None:
    text = RECIPE.split("### Snapshot matrix")[0] + "## Controllers / expression\n"
    errors, warns = run(check_preset, tmp_path, text)
    assert errors == []
    assert any("Snapshot matrix" in w for w in warns)
    assert any("## Powercab setup" in w for w in warns)


def test_scalar_value_strips_comment_and_quotes(check_preset: ModuleType) -> None:
    assert check_preset.scalar_value("frfr     # frfr | speaker-model | ir") == "frfr"
    assert check_preset.scalar_value('"Flat #1"  # by hand') == "Flat #1"
