"""Curated beginner Python snippets with one intended issue each.

The label is the issue the example was written to show. It is not a proof,
produced by running the code, that the snippet is wrong. `why` is for people
reading the dataset. Training uses `code` and `label` only.
"""

from __future__ import annotations

import ast
import textwrap

import pandas as pd

LABELS = [
    "clean",
    "naming",
    "logic",
    "efficiency",
    "readability",
    "syntax",
]

VARIANTS = [
    {
        "fn": "summarize_price",
        "Fn": "SummarizePrice",
        "item": "price",
        "items": "prices",
        "Items": "Prices",
        "other": "tax",
        "limit": "10",
        "cutoff": "4",
        "short_fn": "f",
        "a": "a",
        "b": "b",
        "s": "s",
        "x": "x",
    },
    {
        "fn": "summarize_score",
        "Fn": "SummarizeScore",
        "item": "score",
        "items": "scores",
        "Items": "Scores",
        "other": "bonus",
        "limit": "5",
        "cutoff": "2",
        "short_fn": "g",
        "a": "b",
        "b": "c",
        "s": "t",
        "x": "y",
    },
    {
        "fn": "summarize_temp",
        "Fn": "SummarizeTemp",
        "item": "temp",
        "items": "temps",
        "Items": "Temps",
        "other": "offset",
        "limit": "8",
        "cutoff": "3",
        "short_fn": "h",
        "a": "c",
        "b": "d",
        "s": "u",
        "x": "z",
    },
    {
        "fn": "summarize_vote",
        "Fn": "SummarizeVote",
        "item": "vote",
        "items": "votes",
        "Items": "Votes",
        "other": "weight",
        "limit": "12",
        "cutoff": "6",
        "short_fn": "p",
        "a": "d",
        "b": "e",
        "s": "v",
        "x": "w",
    },
]


def _block(template: str) -> str:
    return textwrap.dedent(template).strip() + "\n"


def average_loop(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            if not {v['items']}:
                return 0.0
            total = 0
            for {v['item']} in {v['items']}:
                total += {v['item']}
            return total / len({v['items']})
        """
    )


def average_loop_camel(v):
    return _block(
        f"""
        def {v['Fn']}({v['Items']}):
            if not {v['Items']}:
                return 0.0
            totalValue = 0
            for currentItem in {v['Items']}:
                totalValue += currentItem
            return totalValue / len({v['Items']})
        """
    )


def filter_above(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            kept = []
            for {v['item']} in {v['items']}:
                if {v['item']} > {v['cutoff']}:
                    kept.append({v['item']})
            return kept
        """
    )


def filter_above_camel(v):
    return _block(
        f"""
        def {v['Fn']}({v['Items']}):
            keptItems = []
            for currentItem in {v['Items']}:
                if currentItem > {v['cutoff']}:
                    keptItems.append(currentItem)
            return keptItems
        """
    )


def count_equals(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            count = 0
            for {v['item']} in {v['items']}:
                if {v['item']} == {v['other']}:
                    count += 1
            return count
        """
    )


def count_equals_cryptic(v):
    return _block(
        f"""
        def {v['short_fn']}({v['a']}, {v['b']}):
            {v['s']} = 0
            for {v['x']} in {v['a']}:
                if {v['x']} == {v['b']}:
                    {v['s']} += 1
            return {v['s']}
        """
    )


def word_lengths(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            lengths = []
            for {v['item']} in {v['items']}:
                lengths.append(len(str({v['item']})))
            return lengths
        """
    )


def word_lengths_camel(v):
    return _block(
        f"""
        def {v['Fn']}({v['Items']}):
            itemLengths = []
            for currentItem in {v['Items']}:
                itemLengths.append(len(str(currentItem)))
            return itemLengths
        """
    )


def running_max(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            if not {v['items']}:
                return None
            best = {v['items']}[0]
            for {v['item']} in {v['items']}:
                if {v['item']} > best:
                    best = {v['item']}
            return best
        """
    )


def running_max_cryptic(v):
    return _block(
        f"""
        def {v['short_fn']}({v['a']}):
            if not {v['a']}:
                return None
            {v['b']} = {v['a']}[0]
            for {v['x']} in {v['a']}:
                if {v['x']} > {v['b']}:
                    {v['b']} = {v['x']}
            return {v['b']}
        """
    )


def index_of(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['item']}):
            for index, value in enumerate({v['items']}):
                if value == {v['item']}:
                    return index
            return -1
        """
    )


def index_of_camel(v):
    return _block(
        f"""
        def {v['Fn']}({v['Items']}, currentItem):
            for itemIndex, itemValue in enumerate({v['Items']}):
                if itemValue == currentItem:
                    return itemIndex
            return -1
        """
    )


def unique_keep_order(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            seen = set()
            ordered = []
            for {v['item']} in {v['items']}:
                if {v['item']} not in seen:
                    seen.add({v['item']})
                    ordered.append({v['item']})
            return ordered
        """
    )


def unique_cryptic(v):
    return _block(
        f"""
        def {v['short_fn']}({v['a']}):
            {v['s']} = set()
            {v['b']} = []
            for {v['x']} in {v['a']}:
                if {v['x']} not in {v['s']}:
                    {v['s']}.add({v['x']})
                    {v['b']}.append({v['x']})
            return {v['b']}
        """
    )


def apply_percent(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}):
            rate = {v['cutoff']} / 100
            return {v['item']} * (1 - rate)
        """
    )


def apply_percent_camel(v):
    return _block(
        f"""
        def {v['Fn']}(currentItem):
            discountRate = {v['cutoff']} / 100
            return currentItem * (1 - discountRate)
        """
    )


def grade_band(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}):
            if {v['item']} >= 90:
                return "A"
            if {v['item']} >= 80:
                return "B"
            if {v['item']} >= 70:
                return "C"
            if {v['item']} >= 60:
                return "D"
            return "F"
        """
    )


def grade_band_cryptic(v):
    return _block(
        f"""
        def {v['short_fn']}({v['a']}):
            if {v['a']} >= 90:
                return "A"
            if {v['a']} >= 80:
                return "B"
            if {v['a']} >= 70:
                return "C"
            if {v['a']} >= 60:
                return "D"
            return "F"
        """
    )


def sum_positive(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            total = 0
            for {v['item']} in {v['items']}:
                if {v['item']} > 0:
                    total += {v['item']}
            return total
        """
    )


def sum_positive_camel(v):
    return _block(
        f"""
        def {v['Fn']}({v['Items']}):
            totalValue = 0
            for currentItem in {v['Items']}:
                if currentItem > 0:
                    totalValue += currentItem
            return totalValue
        """
    )


def first_and_last(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            if not {v['items']}:
                return None
            return {v['items']}[0], {v['items']}[-1]
        """
    )


def first_and_last_cryptic(v):
    return _block(
        f"""
        def {v['short_fn']}({v['a']}):
            if not {v['a']}:
                return None
            return {v['a']}[0], {v['a']}[-1]
        """
    )


def clip_value(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}):
            lower = {v['cutoff']}
            upper = {v['limit']}
            if {v['item']} < lower:
                return lower
            if {v['item']} > upper:
                return upper
            return {v['item']}
        """
    )


def clip_value_camel(v):
    return _block(
        f"""
        def {v['Fn']}(currentItem):
            lowerBound = {v['cutoff']}
            upperBound = {v['limit']}
            if currentItem < lowerBound:
                return lowerBound
            if currentItem > upperBound:
                return upperBound
            return currentItem
        """
    )


def index_past_end(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            last = {v['items']}[len({v['items']})]
            return last
        """
    )


def skip_first(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            copied = []
            for index in range(1, len({v['items']})):
                copied.append({v['items']}[index])
            return copied
        """
    )


def mutable_default(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, bucket=[]):
            bucket.append({v['item']})
            return bucket
        """
    )


def lost_swap(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, {v['other']}):
            {v['item']} = {v['other']}
            {v['other']} = {v['item']}
            return {v['item']}, {v['other']}
        """
    )


def product_from_zero(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            product = 0
            for {v['item']} in {v['items']}:
                product *= {v['item']}
            return product
        """
    )


def divide_by_fixed(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            total = 0
            for {v['item']} in {v['items']}:
                total += {v['item']}
            return total / {v['limit']}
        """
    )


def return_first_only(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            matches = []
            for {v['item']} in {v['items']}:
                if {v['item']} == {v['other']}:
                    matches.append({v['item']})
                    return matches
            return matches
        """
    )


def identity_compare(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, {v['other']}):
            if {v['item']} is {v['other']}:
                return True
            return False
        """
    )


def late_binding(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            saved = []
            for {v['item']} in {v['items']}:
                saved.append(lambda: {v['item']})
            return [call() for call in saved]
        """
    )


def shadow_sum(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            sum = 0
            for {v['item']} in {v['items']}:
                sum = sum + {v['item']}
            return sum({v['items']})
        """
    )


def remove_while_loop(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            for {v['item']} in {v['items']}:
                if {v['item']} == {v['other']}:
                    {v['items']}.remove({v['item']})
            return {v['items']}
        """
    )


def min_starts_at_zero(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            smallest = 0
            for {v['item']} in {v['items']}:
                if {v['item']} < smallest:
                    smallest = {v['item']}
            return smallest
        """
    )


def string_concat(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            text = ""
            for {v['item']} in {v['items']}:
                text += str({v['item']})
            return text
        """
    )


def insert_front(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            ordered = []
            for {v['item']} in {v['items']}:
                ordered.insert(0, {v['item']})
            return ordered
        """
    )


def quadratic_pairs(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            count = 0
            for {v['item']} in {v['items']}:
                for value in {v['other']}:
                    if {v['item']} == value:
                        count += 1
            return count
        """
    )


def sort_inside(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            winners = []
            for {v['item']} in {v['items']}:
                ordered = sorted({v['items']})
                if {v['item']} == ordered[-1]:
                    winners.append({v['item']})
            return winners
        """
    )


def repeated_max(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            peaks = []
            for index in range(len({v['items']})):
                peaks.append(max({v['items']}[: index + 1]))
            return peaks
        """
    )


def prefix_copy(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            totals = []
            for index in range(len({v['items']})):
                chunk = {v['items']}[: index + 1]
                totals.append(sum(chunk))
            return totals
        """
    )


def repeated_split(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            text = ",".join(str({v['item']}) for {v['item']} in {v['items']})
            parts = []
            for _ in {v['items']}:
                parts.append(text.split(","))
            return parts
        """
    )


def naive_fib(v):
    return _block(
        f"""
        def {v['fn']}(limit):
            def fib(n):
                if n <= 1:
                    return n
                return fib(n - 1) + fib(n - 2)
            return fib(limit)
        """
    )


def list_membership(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            found = []
            for {v['item']} in {v['items']}:
                if {v['item']} in list({v['other']}):
                    found.append({v['item']})
            return found
        """
    )


def rebuild_copy(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            copied = []
            for {v['item']} in {v['items']}:
                copied = list(copied)
                copied.append({v['item']})
            return copied
        """
    )


def pairwise_strings(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            pairs = []
            for left in range(len({v['items']})):
                for right in range(len({v['items']})):
                    pairs.append(str({v['items']}[left]) + ":" + str({v['items']}[right]))
            return pairs
        """
    )


def recount_each_time(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            counts = []
            for {v['item']} in {v['items']}:
                seen = 0
                for value in {v['other']}:
                    if value == {v['item']}:
                        seen += 1
                counts.append(seen)
            return counts
        """
    )


def deep_grades(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}):
            if {v['item']} >= 90:
                if {v['item']} >= 93:
                    if {v['item']} >= 95:
                        if {v['item']} >= 97:
                            if {v['item']} >= 99:
                                if {v['item']} >= 100:
                                    return "top"
                            return "A+"
                        return "A"
                    return "A-"
                return "B+"
            if {v['item']} >= 80:
                return "B"
            if {v['item']} >= 70:
                return "C"
            if {v['item']} >= 60:
                return "D"
            return "F"
        """
    )


def long_message(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, {v['other']}):
            return str({v['item']}) + " | " + str({v['other']}) + " | keep this student note on one line so a reader must scroll sideways before the thought ends and then read the same point about clarity again"
        """
    )


def magic_invoice(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, {v['other']}):
            total = {v['item']} + 15
            total = total + {v['other']} * 20
            total = total - 7
            if total > 40:
                total = total + 2
            if total > 9:
                total = total - 13
            return total + 5
        """
    )


def copy_paste_status(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}):
            if {v['item']} == "red":
                status = "stop"
                note = "red means stop for this draft"
                code = 2
            if {v['item']} == "yellow":
                status = "wait"
                note = "yellow means wait for this draft"
                code = 3
            if {v['item']} == "green":
                status = "go"
                note = "green means go for this draft"
                code = 4
            if {v['item']} not in ("red", "yellow", "green"):
                status = "unknown"
                note = "other means unknown for this draft"
                code = 5
            return status, note, code
        """
    )


def dense_decision(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, {v['other']}):
            if {v['item']} > {v['limit']}:
                if {v['other']} > {v['limit']}:
                    if {v['item']} > {v['other']}:
                        if {v['item']} - {v['other']} > {v['cutoff']}:
                            if {v['other']} > {v['cutoff']}:
                                if {v['item']} > {v['cutoff']}:
                                    return "high"
                                return "mixed"
                            return "gap"
                        return "close"
                    return "other"
                return "item"
            return "low"
        """
    )


def nested_search(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            for {v['item']} in {v['items']}:
                if {v['item']} > {v['cutoff']}:
                    for value in {v['other']}:
                        if value > {v['cutoff']}:
                            if {v['item']} == value:
                                if {v['item']} > {v['limit']}:
                                    if value > 0:
                                        return {v['item']}
            return None
        """
    )


def boolean_wall(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}, {v['other']}):
            ready = {v['item']} > {v['cutoff']} and {v['other']} > {v['cutoff']} and {v['item']} < {v['limit']} and {v['other']} < {v['limit']} and {v['item']} != {v['other']} and ({v['item']} + {v['other']}) > {v['cutoff']} and ({v['item']} * {v['other']}) >= 0 and str({v['item']}) != "" and str({v['other']}) != ""
            if ready:
                return "yes"
            return "no"
        """
    )


def wide_expression(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            return ", ".join(str({v['item']}) for {v['item']} in {v['items']}) + " :: " + " ".join(reversed([str({v['item']}) for {v['item']} in {v['items']}])) + " :: end of the very long student expression that should have been split"
        """
    )


def repeated_threshold(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            kept = []
            for {v['item']} in {v['items']}:
                if {v['item']} > 17 and {v['item']} < 43 and {v['item']} != 21 and {v['item']} != 22 and {v['item']} != 29 and {v['item']} % 5 != 0:
                    kept.append({v['item']})
            return kept
        """
    )


def stacked_conditions(v):
    return _block(
        f"""
        def {v['fn']}({v['item']}):
            if {v['item']} > {v['cutoff']}:
                if {v['item']} > {v['limit']}:
                    if {v['item']} > 20:
                        if {v['item']} > 30:
                            if {v['item']} > 40:
                                if {v['item']} > 50:
                                    return "huge"
                                return "large"
                            return "big"
                        return "medium"
                    return "small"
                return "minor"
            return "tiny"
        """
    )


def noisy_comments(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}):
            # draft note
            # draft note
            # draft note
            total = 0
            # draft note
            for {v['item']} in {v['items']}:
                # draft note
                total += {v['item']}
                # draft note
            # draft note
            # draft note
            # draft note
            return total
        """
    )


def one_block_report(v):
    return _block(
        f"""
        def {v['fn']}({v['items']}, {v['other']}):
            if {v['items']}:
                if {v['items']}[0] > {v['cutoff']}:
                    if {v['other']} > {v['cutoff']}:
                        if len({v['items']}) > 2:
                            if {v['items']}[-1] > {v['items']}[0]:
                                if {v['other']} < {v['limit']}:
                                    header = "Report " + str(15)
                                    body = header + " / " + str(27) + " / " + str({v['other']})
                                    footer = body + " / " + str(33)
                                    return footer
                                return "over"
                            return "flat"
                        return "short"
                    return "side"
                return "low"
            return "empty"
        """
    )


def missing_colon_def(v):
    return f"def {v['fn']}({v['items']})\n    return {v['items']}\n"


def missing_colon_if(v):
    return (
        f"def {v['fn']}({v['item']}):\n"
        f"    if {v['item']} > {v['cutoff']}\n"
        f"        return {v['item']}\n"
        f"    return 0\n"
    )


def missing_colon_for(v):
    return (
        f"def {v['fn']}({v['items']}):\n"
        f"    total = 0\n"
        f"    for {v['item']} in {v['items']}\n"
        f"        total += {v['item']}\n"
        f"    return total\n"
    )


def missing_paren(v):
    return f"def {v['fn']}({v['items']}:\n    return len({v['items']})\n"


def missing_bracket(v):
    return f"def {v['fn']}({v['items']}):\n    return {v['items']}[0\n"


def else_if_word(v):
    return (
        f"def {v['fn']}({v['item']}):\n"
        f"    if {v['item']} > {v['limit']}:\n"
        f"        return 1\n"
        f"    else if {v['item']} > 0:\n"
        f"        return 0\n"
        f"    return -1\n"
    )


def double_ampersand(v):
    return (
        f"def {v['fn']}({v['item']}, {v['other']}):\n"
        f"    if {v['item']} > 0 && {v['other']} > 0:\n"
        f"        return True\n"
        f"    return False\n"
    )


def increment(v):
    return (
        f"def {v['fn']}({v['item']}):\n"
        f"    {v['item']}++\n"
        f"    return {v['item']}\n"
    )


def unclosed_string(v):
    return f"def {v['fn']}():\n    label = \"hello\n    return label\n"


def bad_indent(v):
    return f"def {v['fn']}({v['items']}):\nreturn {v['items']}\n"


def print_statement(v):
    return (
        f"def {v['fn']}({v['item']}):\n"
        f"    print {v['item']}\n"
        f"    return {v['item']}\n"
    )


def let_binding(v):
    return (
        f"def {v['fn']}():\n"
        f"    let {v['item']} = {v['limit']}\n"
        f"    return {v['item']}\n"
    )


SPECS = [
    ("clean", "average_loop", "Empty list returns 0.0, otherwise this is a normal average.", average_loop),
    ("clean", "filter_above", "Keeps values above a named cutoff.", filter_above),
    ("clean", "count_equals", "Counts exact matches with a running total.", count_equals),
    ("clean", "word_lengths", "Collects the length of each value.", word_lengths),
    ("clean", "running_max", "Tracks the largest value seen so far, and handles an empty list.", running_max),
    ("clean", "index_of", "Returns the first matching index, or -1 when nothing matches.", index_of),
    ("clean", "unique_keep_order", "Keeps the first copy of each value and remembers them in a set.", unique_keep_order),
    ("clean", "apply_percent", "Turns a percent into a rate, then applies it once.", apply_percent),
    ("clean", "grade_band", "Uses a flat series of thresholds for letter grades.", grade_band),
    ("clean", "sum_positive", "Adds only the values that are greater than zero.", sum_positive),
    ("clean", "first_and_last", "Returns both ends, and None when the list is empty.", first_and_last),
    ("clean", "clip_value", "Limits a number to a lower and upper bound.", clip_value),
    ("naming", "average_loop_camel", "Same average as the clean version, with camelCase names.", average_loop_camel),
    ("naming", "filter_above_camel", "Same filter as the clean version, with camelCase names.", filter_above_camel),
    ("naming", "count_equals_cryptic", "Same count as the clean version, but every name is one letter.", count_equals_cryptic),
    ("naming", "word_lengths_camel", "Same length list as the clean version, with camelCase names.", word_lengths_camel),
    ("naming", "running_max_cryptic", "Same maximum as the clean version, but every name is one letter.", running_max_cryptic),
    ("naming", "index_of_camel", "Same search as the clean version, with camelCase names.", index_of_camel),
    ("naming", "unique_cryptic", "Same unique-list idea, but every name is one letter.", unique_cryptic),
    ("naming", "apply_percent_camel", "Same percent math, with camelCase names.", apply_percent_camel),
    ("naming", "grade_band_cryptic", "Same grade bands, but the function and argument are one letter.", grade_band_cryptic),
    ("naming", "sum_positive_camel", "Same positive sum, with camelCase names.", sum_positive_camel),
    ("naming", "first_and_last_cryptic", "Same pair of ends, but every name is one letter.", first_and_last_cryptic),
    ("naming", "clip_value_camel", "Same clip, with camelCase names.", clip_value_camel),
    ("logic", "index_past_end", "Uses len(items) as an index, which is one past the last item.", index_past_end),
    ("logic", "skip_first", "Builds a copy but starts the range at 1, so the first item disappears.", skip_first),
    ("logic", "mutable_default", "A default list is shared by later calls that omit the argument.", mutable_default),
    ("logic", "lost_swap", "The second assignment copies the new value, so the first value is gone.", lost_swap),
    ("logic", "product_from_zero", "A product that starts at 0 stays 0 no matter what you multiply.", product_from_zero),
    ("logic", "divide_by_fixed", "Divides by a fixed number instead of by how many items were added.", divide_by_fixed),
    ("logic", "return_first_only", "Returns inside the loop, so later matches are never collected.", return_first_only),
    ("logic", "identity_compare", "Uses is, which checks identity, where == checks the value.", identity_compare),
    ("logic", "late_binding", "Each lambda reads the loop variable later, so they all see the last value.", late_binding),
    ("logic", "shadow_sum", "The name sum is used as a number, then called as the built-in function.", shadow_sum),
    ("logic", "remove_while_loop", "Removes items from the same list the loop is walking.", remove_while_loop),
    ("logic", "min_starts_at_zero", "The smallest value starts at 0, so positive numbers never replace it.", min_starts_at_zero),
    ("efficiency", "string_concat", "Adds onto a string inside a loop instead of joining the parts once.", string_concat),
    ("efficiency", "insert_front", "insert(0) shifts every earlier item on each step of a reverse.", insert_front),
    ("efficiency", "quadratic_pairs", "Compares every item with every other item using two loops.", quadratic_pairs),
    ("efficiency", "sort_inside", "Sorts the whole list again on every pass just to find the largest value.", sort_inside),
    ("efficiency", "repeated_max", "Recomputes max on a growing slice for every prefix.", repeated_max),
    ("efficiency", "prefix_copy", "Copies a longer prefix and sums it again on every step.", prefix_copy),
    ("efficiency", "repeated_split", "Splits the same text once per item even though the text never changes.", repeated_split),
    ("efficiency", "naive_fib", "Recomputes the same Fibonacci values many times.", naive_fib),
    ("efficiency", "list_membership", "Rebuilds a list and scans it on every step of the loop.", list_membership),
    ("efficiency", "rebuild_copy", "Copies the whole result list before each append.", rebuild_copy),
    ("efficiency", "pairwise_strings", "Builds every pair, including pairs a set lookup would not need to spell out.", pairwise_strings),
    ("efficiency", "recount_each_time", "Counts matches from scratch for every item.", recount_each_time),
    ("readability", "deep_grades", "Letter grades are buried under many nested if statements.", deep_grades),
    ("readability", "long_message", "One return line is too long to read without scrolling.", long_message),
    ("readability", "magic_invoice", "Several unexplained numbers are added and subtracted in a total.", magic_invoice),
    ("readability", "copy_paste_status", "The same three assignments are pasted for each color.", copy_paste_status),
    ("readability", "dense_decision", "Six levels of if hide a small decision.", dense_decision),
    ("readability", "nested_search", "A search sits inside several layers of conditions and loops.", nested_search),
    ("readability", "boolean_wall", "One boolean line chains many comparisons.", boolean_wall),
    ("readability", "wide_expression", "Joins, reverses, and labels data in one wide expression.", wide_expression),
    ("readability", "repeated_threshold", "The same cutoffs are written as bare numbers instead of names.", repeated_threshold),
    ("readability", "stacked_conditions", "A ladder of thresholds is nested instead of written flat.", stacked_conditions),
    ("readability", "noisy_comments", "The comments repeat the word draft and do not explain the total.", noisy_comments),
    ("readability", "one_block_report", "A report is built inside a deep nest, with unexplained numbers.", one_block_report),
    ("syntax", "missing_colon_def", "The def line is missing its colon.", missing_colon_def),
    ("syntax", "missing_colon_if", "The if line is missing its colon.", missing_colon_if),
    ("syntax", "missing_colon_for", "The for line is missing its colon.", missing_colon_for),
    ("syntax", "missing_paren", "The parameter list is missing a closing parenthesis.", missing_paren),
    ("syntax", "missing_bracket", "The index is missing a closing bracket.", missing_bracket),
    ("syntax", "else_if_word", "else if is not Python. The keyword is elif.", else_if_word),
    ("syntax", "double_ampersand", "&& is not Python. The keyword is and.", double_ampersand),
    ("syntax", "increment", "++ is not Python. Add 1 with += 1.", increment),
    ("syntax", "unclosed_string", "The opening quote never closes.", unclosed_string),
    ("syntax", "bad_indent", "The return line is not indented inside the function.", bad_indent),
    ("syntax", "print_statement", "print is a function in Python 3 and needs parentheses.", print_statement),
    ("syntax", "let_binding", "let is not a Python keyword.", let_binding),
]


def build_records() -> list[dict[str, str]]:
    records = []
    for label, family, why, builder in SPECS:
        for variant in VARIANTS:
            code = builder(variant)
            records.append(
                {
                    "code": code,
                    "label": label,
                    "family": family,
                    "why": why,
                }
            )
    return records


def _parses(code: str) -> bool:
    try:
        ast.parse(code)
    except SyntaxError:
        return False
    return True


def validate_frame(df: pd.DataFrame) -> None:
    families = df.groupby("family")["label"].nunique()
    shared = families[families != 1]
    if not shared.empty:
        raise AssertionError(f"Families used for more than one label: {list(shared.index)}")

    counts = df["label"].value_counts()
    if set(counts.index) != set(LABELS):
        raise AssertionError(f"Unexpected labels: {sorted(counts.index)}")
    if counts.nunique() != 1:
        raise AssertionError(f"Unbalanced labels: {counts.to_dict()}")

    family_counts = df.groupby(["label", "family"]).size()
    if family_counts.min() != family_counts.max():
        raise AssertionError("Not every family has the same number of snippets")
    if df.groupby("label")["family"].nunique().min() < 2:
        raise AssertionError("Each label needs more than one family for a grouped split")

    for row in df.itertuples(index=False):
        parsed = _parses(row.code)
        if row.label == "syntax" and parsed:
            raise AssertionError(f"Syntax family parsed: {row.family}\n{row.code}")
        if row.label != "syntax" and not parsed:
            raise AssertionError(f"Non-syntax family did not parse: {row.family}\n{row.code}")

    if df["code"].duplicated().any():
        raise AssertionError("Duplicate snippet source")


def build_dataframe() -> pd.DataFrame:
    frame = pd.DataFrame(build_records())
    validate_frame(frame)
    frame = frame.sort_values(["label", "family", "code"]).reset_index(drop=True)
    frame.insert(0, "snippet_id", [f"S{i:04d}" for i in range(len(frame))])
    return frame


def write_snippets(path) -> pd.DataFrame:
    frame = build_dataframe()
    path = path if hasattr(path, "parent") else __import__("pathlib").Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    return frame
