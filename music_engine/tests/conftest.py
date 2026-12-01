"""
Shared pytest fixtures and configuration for music_engine tests.
"""

import os
import sys

import pytest

from music_engine.models import Arpeggio, Chord, Note, Progression, Scale

# Add project root to path for web_app imports
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


@pytest.fixture(scope="session")
def client():
    """Create a test client for the Flask app."""
    from web_app.app import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client


@pytest.fixture
def sample_note():
    """Create a sample note for testing."""
    return Note('C4')


@pytest.fixture
def sample_chord():
    """Create a sample major chord for testing."""
    return Chord('C', 'maj')


@pytest.fixture
def sample_minor_chord():
    """Create a sample minor chord for testing."""
    return Chord('A', 'min')


@pytest.fixture
def sample_major_scale():
    """Create a sample major scale for testing."""
    return Scale('C', 'major')


@pytest.fixture
def sample_minor_scale():
    """Create a sample natural minor scale for testing."""
    return Scale('A', 'minor')


@pytest.fixture
def sample_arpeggio():
    """Create a sample arpeggio for testing."""
    chord = Chord('C', 'maj')
    return Arpeggio(chord, 'up')


@pytest.fixture
def sample_progression():
    """Create a sample chord progression for testing."""
    chords = [
        Chord('C', 'maj'),
        Chord('F', 'maj'),
        Chord('G', 'dom7'),
        Chord('C', 'maj')
    ]
    return Progression(chords, 'C')


@pytest.fixture
def sample_chords():
    """Create a list of sample chords for testing."""
    return [
        Chord('C', 'maj'),
        Chord('D', 'min'),
        Chord('E', 'min'),
        Chord('F', 'maj'),
        Chord('G', 'dom7'),
        Chord('A', 'min'),
        Chord('B', 'dim')
    ]


@pytest.fixture
def all_scale_types():
    """Return all available scale types."""
    return [
        'major', 'minor', 'minor_harmonic', 'minor_melodic',
        'dorian', 'phrygian', 'lydian', 'mixolydian', 'locrian',
        'pentatonic_major', 'pentatonic_minor', 'blues_minor',
        'whole_tone', 'chromatic', 'diminished'
    ]


@pytest.fixture
def all_chord_qualities():
    """Return all available chord qualities."""
    return [
        'maj', 'min', 'dim', 'aug',
        'dom7', 'maj7', 'min7', 'dim7',
        'sus2', 'sus4',
        'dom9', 'dom11', 'dom13',
        'maj9', 'min9', 'min11', 'min13'
    ]


@pytest.fixture(scope="session")
def test_output_dir(tmp_path_factory):
    """Create a temporary directory for test outputs."""
    return tmp_path_factory.mktemp("test_outputs")

