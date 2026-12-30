"""The Markdown reflow: one sentence per line, and nothing that changes the render."""

from __future__ import annotations

from types import ModuleType


def test_sentences_get_their_own_lines(reflow_markdown: ModuleType) -> None:
    text = "First sentence here. Second one\nwraps badly. Third!\n"
    assert reflow_markdown.reflow(text) == "First sentence here.\nSecond one wraps badly.\nThird!\n"


def test_abbreviations_and_initials_do_not_split(reflow_markdown: ModuleType) -> None:
    text = "Use a boost, e.g. Minotaur, vs. Scream 808. J. Smith agrees.\n"
    assert (
        reflow_markdown.reflow(text)
        == "Use a boost, e.g. Minotaur, vs. Scream 808.\nJ. Smith agrees.\n"
    )


def test_code_spans_and_links_stay_whole(reflow_markdown: ModuleType) -> None:
    text = "Run `a. B c` now. See [the docs. Really](http://x/y z) please.\n"
    assert (
        reflow_markdown.reflow(text)
        == "Run `a. B c` now.\nSee [the docs. Really](http://x/y z) please.\n"
    )


def test_long_sentence_breaks_after_a_clause(reflow_markdown: ModuleType) -> None:
    text = ("word " * 14).strip() + ", " + ("more " * 14).strip() + ".\n"
    lines = reflow_markdown.reflow(text).split("\n")
    assert lines[0].endswith(",")
    assert all(len(line) <= reflow_markdown.WIDTH for line in lines)


def test_list_items_keep_marker_and_indent(reflow_markdown: ModuleType) -> None:
    text = "- [ ] One thing. Then\n  another.\n1. Step one. Step two.\n   - Nested. Item.\n"
    assert reflow_markdown.reflow(text) == (
        "- [ ] One thing.\n      Then another.\n"
        "1. Step one.\n   Step two.\n   - Nested.\n     Item.\n"
    )


def test_block_quotes_keep_their_marks(reflow_markdown: ModuleType) -> None:
    text = "> [!NOTE]\n> One. Two\n> three.\n"
    assert reflow_markdown.reflow(text) == "> [!NOTE]\n> One.\n> Two three.\n"


def test_quote_prefix_splits_the_same_way_for_every_spacing(reflow_markdown: ModuleType) -> None:
    assert reflow_markdown.split_prefix("> > text") == ("> > ", "", "text")
    assert reflow_markdown.split_prefix(">\t>text") == (">\t>", "", "text")
    assert reflow_markdown.split_prefix(">  text") == ("> ", " ", "text")
    assert reflow_markdown.split_prefix("  text") == ("", "  ", "text")
    assert reflow_markdown.split_prefix(" > - item") == (" > ", "- ", "item")


def test_quote_prefix_does_not_backtrack_exponentially(reflow_markdown: ModuleType) -> None:
    # Took minutes with the old pattern; the embedded newline is what forces backtracking.
    line = ">" + "\t>" * 40 + "\nx"
    assert reflow_markdown.QUOTE_RE.match(line) is None


def test_no_line_may_start_like_a_list_or_heading(reflow_markdown: ModuleType) -> None:
    text = "The count is high. 1. is not a list here. - neither is this. # nor this.\n"
    out = reflow_markdown.reflow(text)
    assert all(not reflow_markdown.starts_block(line) for line in out.split("\n") if line)


def test_non_prose_is_left_alone(reflow_markdown: ModuleType) -> None:
    text = (
        "---\nname: A. B. c\n---\n\n# Title. Here\n\n"
        "| a | b |\n|---|---|\n| One. Two. | x |\n\n"
        "```text\nOne. Two.\n```\n\n"
        "<!-- x:start (generated) -->\n\nOne. Two.\n\n<!-- x:end -->\n\n"
        "Hard break.  \nStays. Put.\n"
    )
    assert reflow_markdown.reflow(text) == text


def test_reflow_is_idempotent(reflow_markdown: ModuleType) -> None:
    text = "A long paragraph. With sentences, and clauses; like this one. Done.\n\n- Item. More.\n"
    once = reflow_markdown.reflow(text)
    assert reflow_markdown.reflow(once) == once
