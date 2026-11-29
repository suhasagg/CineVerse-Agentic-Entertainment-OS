"""Shared parent/child channels. Parallel branches own disjoint output keys."""
from typing import Annotated, Any, TypedDict


def merge_maps(left: dict, right: dict) -> dict:
    return {**left, **right}


class ProductionState(TypedDict, total=False):
    brief: dict[str, Any]
    context: list[dict]
    outputs: Annotated[dict[str, Any], merge_maps]
    specialist_trace: Annotated[dict[str, Any], merge_maps]
    decisions: Annotated[dict[str, Any], merge_maps]
    domains: list[str]
    repairs: int
    review: dict
    result: dict
    approval: dict
