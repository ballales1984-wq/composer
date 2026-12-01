"""Tests for core modules with historically low coverage."""

import pytest

from music_engine.core.arpeggios import ArpeggioBuilder
from music_engine.core.intervals import Interval, get_interval, interval_to_semitones
from music_engine.core.notes import NoteSystem
from music_engine.core.progressions import ProgressionAnalyzer
from music_engine.exceptions import InvalidNoteError
from music_engine.models import Chord, Note


class TestInterval:
    """Interval arithmetic and naming."""

    def test_simple_interval_properties(self):
        i = Interval(4)
        assert i.semitones == 4
        assert i.name == 'major 3rd'
        assert i.short_name == 'M3'
        assert i.is_perfect is False
        assert i.is_major_minor is True

    def test_perfect_interval(self):
        i = Interval(7)
        assert i.is_perfect is True
        assert i.short_name == 'P5'

    def test_tritone_is_dissonant(self):
        i = Interval(6)
        assert i.short_name == 'TT'
        assert i.is_dissonance is True
        assert i.is_consonance is False

    def test_compound_interval(self):
        i = Interval(14)
        assert i.simple_semitones == 2
        assert i.octaves == 1
        assert i.semitones == 14

    def test_between(self):
        # between() returns the shortest distance between the two pitch classes.
        assert Interval.between(0, 4).semitones == 4
        assert Interval.between(0, 7).semitones == 5
        assert Interval.between(7, 0).semitones == 5

    def test_from_quality_and_number(self):
        assert Interval.from_quality_and_number('P', 5).semitones == 7
        assert Interval.from_quality_and_number('M', 3).semitones == 4

    def test_invert(self):
        assert Interval(5).invert().semitones == 7
        assert Interval(4).invert().semitones == 8

    def test_transpose(self):
        assert Interval(2).transpose(2).semitones == 4

    def test_arithmetic_and_comparison(self):
        assert Interval(2) + 2 == Interval(4)
        assert Interval(4) - 2 == Interval(2)
        assert Interval(2) * 2 == Interval(4)
        assert Interval(2) < Interval(4)
        assert Interval(2) == Interval(2)
        assert hash(Interval(2)) == hash(Interval(2))
        assert Interval(2) != Interval(3)

    def test_string_representations(self):
        assert str(Interval(4)) == 'major 3rd'
        assert 'Interval' in repr(Interval(4))

    def test_helpers(self):
        assert get_interval(7).semitones == 7
        assert interval_to_semitones('perfect 5th') == 7


class TestNoteSystem:
    """Note utility helpers."""

    def test_chromatic_scale(self):
        notes = NoteSystem.chromatic_scale('C', 1)
        assert len(notes) == 12
        assert notes[0].name == 'C4'

    def test_chromatic_scale_two_octaves(self):
        notes = NoteSystem.chromatic_scale('C', 2)
        assert len(notes) == 23

    def test_circle_of_fifths(self):
        notes = NoteSystem.circle_of_fifths('C')
        assert len(notes) == 12
        assert notes[1].name.startswith('G')

    def test_circle_of_fifths_counterclockwise(self):
        notes = NoteSystem.circle_of_fifths('C', direction='counterclockwise')
        assert notes[1].name.startswith('F')

    def test_enharmonic_equivalents(self):
        equivalents = NoteSystem.get_enharmonic_equivalents('C#')
        assert any(n.name.startswith('D') for n in equivalents)

    def test_find_notes_by_interval(self):
        notes = NoteSystem.find_notes_by_interval('C', 7)
        assert any(n.name.startswith('G') for n in notes)

    def test_transpose_notes(self):
        notes = NoteSystem.transpose_notes(['C', 'E', 'G'], 2)
        assert [n.name[0] for n in notes] == ['D', 'F', 'A']

    def test_notes_to_semitones_roundtrip(self):
        semitones = NoteSystem.notes_to_semitones(['C', 'E', 'G'])
        assert semitones == [60, 64, 67]
        notes = NoteSystem.semitones_to_notes([0, 4, 7])
        assert [n.chroma for n in notes] == [0, 4, 7]
        assert [n.name for n in notes] == ['C4', 'E4', 'G4']

    def test_frequency_a4(self):
        assert NoteSystem.get_note_frequency(Note('A4')) == pytest.approx(440.0, abs=0.5)
        assert NoteSystem.get_note_frequency('A', octave=3) == pytest.approx(220.0, abs=0.5)

    def test_frequency_to_note(self):
        note, octave = NoteSystem.frequency_to_note(440.0)
        assert note.name.startswith('A')
        assert octave == 4

    def test_validate_and_normalize(self):
        assert NoteSystem.validate_note_name('C#') is True
        with pytest.raises(InvalidNoteError):
            NoteSystem.validate_note_name('H')
        assert NoteSystem.normalize_note_name('c') == 'C4'


class TestProgressionAnalyzer:
    """Progression analysis helpers."""

    def test_analyze_progression(self):
        progression = ProgressionAnalyzer.analyze_progression(['C', 'F', 'G'])
        assert len(progression.chords) == 3

    def test_detect_key(self):
        key = ProgressionAnalyzer.detect_key(['C', 'F', 'G'])
        assert key is not None
        assert key.name.startswith('C')

    def test_complexity(self):
        assert ProgressionAnalyzer.get_progression_complexity(['C', 'F', 'G']) in (
            'simple', 'moderate', 'complex'
        )

    def test_transpose_progression(self):
        transposed = ProgressionAnalyzer.transpose_progression(['C', 'F', 'G'], 2)
        assert transposed[0].root.name.startswith('D')

    def test_cadences(self):
        cadences = ProgressionAnalyzer.get_progression_cadences(['G', 'C'])
        assert isinstance(cadences, list)

    def test_length_and_split(self):
        chords = [Chord('C', 'maj'), Chord('F', 'maj'), Chord('G', 'maj'), Chord('C', 'maj')]
        assert ProgressionAnalyzer.get_progression_length(chords) == 4
        first, second = ProgressionAnalyzer.split_progression(chords, 2)
        assert len(first) == 2
        assert len(second) == 2

    def test_create_from_roman_numerals(self):
        progression = ProgressionAnalyzer.create_progression_from_roman_numerals(
            ['I', 'IV', 'V'], 'C'
        )
        assert len(progression.chords) == 3

    def test_module_level_helpers(self):
        from music_engine.core.progressions import analyze, find_scales, suggest_scales

        assert len(analyze(['C', 'F', 'G']).chords) == 3
        assert isinstance(find_scales(['C', 'F', 'G']), list)
        assert isinstance(suggest_scales(['C', 'F', 'G']), list)


class TestArpeggioBuilder:
    """Arpeggio generation."""

    def test_from_chord(self):
        arpeggio = ArpeggioBuilder.from_chord(Chord('C', 'maj'))
        assert [n.chroma for n in arpeggio.notes] == [0, 4, 7]

    def test_major_triad(self):
        arpeggio = ArpeggioBuilder.major_triad('C')
        assert [n.name[0] for n in arpeggio.notes] == ['C', 'E', 'G']

    def test_minor_triad(self):
        arpeggio = ArpeggioBuilder.minor_triad('A')
        assert [n.name[0] for n in arpeggio.notes] == ['A', 'C', 'E']

    def test_dominant7(self):
        arpeggio = ArpeggioBuilder.dominant7('G')
        assert [n.chroma for n in arpeggio.notes] == [7, 11, 2, 5]

    def test_major_scale(self):
        arpeggio = ArpeggioBuilder.major_scale('C')
        assert len(arpeggio.notes) == 7
        assert arpeggio.notes[0].name.startswith('C')

    def test_from_scale(self):
        from music_engine.models import Scale

        arpeggio = ArpeggioBuilder.from_scale(Scale('C', 'major'))
        assert len(arpeggio.notes) >= 7
