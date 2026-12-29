"""The recipe renderer: chain diagram shapes, stomp diagram, checklist, markers."""

from __future__ import annotations

from types import ModuleType

import pytest

HEADER = ["| # | Block | Model | Key params | Path | Notes |", "|---|---|---|---|---|---|"]


def chain_of(render_recipe: ModuleType, rows: list[str]) -> object:
    chain = render_recipe.parse_chain(["## Signal chain", "", *HEADER, *rows])
    assert chain is not None
    return chain


def test_single_path_is_one_row(render_recipe: ModuleType) -> None:
    chain = chain_of(
        render_recipe,
        [
            "| 1 | Drive | `Minotaur` | Gain 4.0; **off** by default | 1A | |",
            "| 2 | Amp | `Brit Plexi` | Drive 9.5 | 1A | |",
        ],
    )
    out = render_recipe.render(chain)
    assert out[0] == "flowchart LR"
    assert '    n1["1 · Drive<br/>Minotaur"]:::off' in out
    assert '    n2["2 · Amp<br/>Brit Plexi"]:::amp' in out
    assert "    in --> n1 --> n2 --> out" in out


def test_off_in_notes_and_routing_rows(render_recipe: ModuleType) -> None:
    chain = chain_of(
        render_recipe,
        [
            "| 0 | Input 1 | Input 1 block gate | Gate ON | 1A | |",
            "| 1 | Phaser | `Script Mod Phase` | Rate 2.5 | 1A | pre-amp; off by default |",
            "| — | Output | Path 1 → Path 2A | serial | 1A | |",
            "| 2 | Amp | `Solid 100` | off for clean tones | 1A | |",
        ],
    )
    assert chain.input_label == "Input 1<br/>Input 1 block gate"
    assert chain.input_num == "0"
    assert [(b.num, b.off) for b in chain.blocks] == [("1", True), ("2", False)]


def test_two_paths_in_series_stack_and_link(render_recipe: ModuleType) -> None:
    chain = chain_of(
        render_recipe,
        ["| 1 | Amp | `A` | x | 1A | |", "| 2 | Cab | `B` | x | 2A | |"],
    )
    out = render_recipe.render(chain)
    assert out[0] == "flowchart TB"
    assert '    subgraph g0["Path 1A"]' in out
    assert '    g0 -- "output to Path 2A" --> g1' in out


def test_mix_rows_make_parallel_lanes(render_recipe: ModuleType) -> None:
    chain = chain_of(
        render_recipe,
        [
            "| 1 | Boost | `P` | x | pre-split | |",
            "| 2 | Amp | `A` | x | 1A | |",
            "| 3 | Amp | `B` | x | 2A | |",
            "| 4 | Delay | `D` | x | Mix | |",
        ],
    )
    out = render_recipe.render(chain)
    assert out[0] == "flowchart LR"
    for edge in (
        "in --> n1",
        "n1 --> n2",
        "n1 --> n3",
        "n2 --> mixer",
        "n3 --> mixer",
        "mixer --> n4",
    ):
        assert f"    {edge}" in out
    assert "    n4 --> out" in out


def test_labels_are_escaped(render_recipe: ModuleType) -> None:
    assert render_recipe.plain('**A** & `B` "c" <d') == "A &amp; B &quot;c&quot; &lt;d"


def test_frontmatter_lists_and_folded_scalars(render_recipe: ModuleType) -> None:
    fm = render_recipe.parse_frontmatter(
        "---\nname: X\namp: One (a)\n  + Two (b)\nsnapshots:\n  - A\n  - B\n"
        'mode: frfr  # note\npc: "Flat #1"\n---\n'
    )
    assert fm["amp"] == "One (a) + Two (b)"
    assert fm["snapshots"] == ["A", "B"]
    assert fm["mode"] == "frfr"
    assert fm["pc"] == "Flat #1"


def test_led_style_takes_the_first_palette_color(render_recipe: ModuleType) -> None:
    assert render_recipe.led_style("**Dark Red** — or Amber") == "stroke:#991b1b,stroke-width:5px"
    assert render_recipe.led_style("**Off** (black chassis) — or **Amber**").endswith(
        "stroke-dasharray:4 4"
    )
    assert render_recipe.led_style("**Amber/Orange**").startswith("stroke:#f59e0b")


RECIPE = """---
name: T
snapshots:
  - Rhythm
  - Lead
powercab_preset: "Flat (FRFR)"
helix_cab: on
---

# T

## Signal chain

| # | Block | Model | Key params | Path | Notes |
|---|---|---|---|---|---|
| 1 | Drive | `Minotaur` | Gain 4.0; off by default | 1A | |
| 2 | Amp | `Brit Plexi` | Drive 9.5 | 1A | |

## Footswitch labels (Stomp mode)

| Assign to | Block | Label | Scribble / short | LED color |
|---|---|---|---|---|
| Stomp 1 | `Minotaur` | Klon | BOOST | **Yellow** |

## Powercab setup
"""


def test_recipe_gets_all_parts_and_is_idempotent(render_recipe: ModuleType) -> None:
    categories = {"Minotaur": "Distortion", "Brit Plexi": "Amp (Agoura Guitar Amp)"}
    once = render_recipe.updated_recipe(RECIPE, categories)
    assert once.count("```mermaid") == 2
    assert "## Build checklist" in once
    assert once.index("## Build checklist") < once.index("## Powercab setup")
    assert "  - 1 · Distortion → `Minotaur`" in once
    assert "- [ ] Bypass the blocks that start off:\n  - 1 · `Minotaur`" in once
    assert "  - 2 · Lead" in once
    assert "- [ ] Powercab: select **Flat (FRFR)** by hand; Helix Cab block **ON**." in once
    assert 's1(["Stomp 1<br/>BOOST<br/>Minotaur"])' in once
    assert render_recipe.updated_recipe(once, categories) == once


def test_editing_the_table_changes_the_diagram(render_recipe: ModuleType) -> None:
    once = render_recipe.updated_recipe(RECIPE, {})
    edited = once.replace("| 2 | Amp | `Brit Plexi` |", "| 2 | Amp | `Solid 100` |")
    again = render_recipe.updated_recipe(edited, {})
    assert "2 · Amp<br/>Solid 100" in again
    assert "2 · Amp<br/>Brit Plexi" not in again


def test_unclosed_marker_is_an_error(render_recipe: ModuleType) -> None:
    once = render_recipe.updated_recipe(RECIPE, {})
    with pytest.raises(ValueError, match="chain-diagram:start marker has no matching end"):
        render_recipe.updated_recipe(once.replace("<!-- chain-diagram:end -->", ""), {})


def test_file_without_a_chain_table_is_unchanged(render_recipe: ModuleType) -> None:
    text = "# Notes\n\n## Signal chain\n\nNothing yet.\n"
    assert render_recipe.updated_recipe(text, {}) == text
