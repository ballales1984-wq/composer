"""Core music theory logic modules."""

from . import arpeggios, chords, ear_training, harmony, intervals, notes, progressions, scales
from .chords import ChordBuilder, dim7, dom7, maj, maj7, min, min7
from .ear_training import (
    Difficulty,
    EarTrainingEngine,
    EarTrainingSession,
    ExerciseQuestion,
    ExerciseResult,
    ExerciseType,
)
from .harmony import HarmonyEngine, analyze, create_harmony_engine
from .intervals import Interval
from .notes import NoteSystem, chromatic_scale, circle_of_fifths
from .progressions import ProgressionAnalyzer, find_scales, suggest_scales
from .scales import ScaleBuilder, blues_minor, dorian, major, minor, mixolydian, pentatonic_minor

__all__ = [
    'notes', 'scales', 'chords', 'arpeggios', 'progressions', 'intervals', 'harmony', 'ear_training',
    'NoteSystem', 'chromatic_scale', 'circle_of_fifths',
    'ScaleBuilder', 'major', 'minor', 'dorian', 'mixolydian', 'pentatonic_minor', 'blues_minor',
    'ChordBuilder', 'maj', 'min', 'dom7', 'min7', 'maj7', 'dim7',
    'Interval',
    'HarmonyEngine', 'analyze', 'create_harmony_engine',
    'ProgressionAnalyzer', 'find_scales', 'suggest_scales',
    'EarTrainingEngine', 'EarTrainingSession', 'ExerciseType', 'Difficulty',
    'ExerciseQuestion', 'ExerciseResult',
]
