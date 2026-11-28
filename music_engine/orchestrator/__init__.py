"""
Orchestrator Module

This module coordinates the music theory engine components,
providing high-level interfaces for chord/scale suggestions,
progression expansion, and genre-specific rules.
"""

from .controller import Coordinator, InputController, OutputFormatter
from .expansion import ContinuationGenerator, ProgressionExpander, SubstitutionHandler
from .genre_rules import BluesRules, GenreDetector, JazzRules, PopRules, RockRules
from .solver import ChordSolver, ConflictResolver, ScaleSolver

__all__ = [
    'InputController',
    'OutputFormatter',
    'Coordinator',
    'ScaleSolver',
    'ChordSolver',
    'ConflictResolver',
    'ProgressionExpander',
    'ContinuationGenerator',
    'SubstitutionHandler',
    'GenreDetector',
    'JazzRules',
    'PopRules',
    'RockRules',
    'BluesRules',
]

