"""
Music Engine - A comprehensive music theory analysis engine for guitarists and musicians.

This package provides tools for:
- Note representation and chromatic scale
- Scale construction (major, minor, modal, pentatonic, blues)
- Chord construction (triads, seventh chords, extended chords)
- Arpeggio generation from chords and scales
- Harmonic progression analysis and scale suggestions
- Ear training exercises for note/chord recognition

Author: AI Music Engineer
Version: 1.0.0
"""

__version__ = "1.0.0"
__author__ = "AI Music Engineer"

# Core modules
from . import integrations
from .core import arpeggios, chords, harmony, intervals, notes, progressions, scales, ear_training
from .models import arpeggio, chord, fretboard, note, progression, scale

__all__ = [
    'notes', 'scales', 'chords', 'arpeggios', 'progressions', 'harmony', 'intervals', 'ear_training',
    'note', 'chord', 'scale', 'arpeggio', 'progression', 'fretboard',
    'integrations'
]
