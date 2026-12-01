"""
Ear Training Module
Provides functionality for note/chord recognition exercises.
"""

from music_engine.models import Note, Chord, Scale
from music_engine.utils.constants import (
    ALL_NOTES, CHORD_INTERVALS, SCALE_INTERVALS, CHORD_QUALITIES
)

import random
from typing import List, Dict, Any, Optional
from dataclasses import dataclass
from enum import Enum


class ExerciseType(Enum):
    """Types of ear training exercises."""
    NOTE_RECOGNITION = "note_recognition"
    INTERVAL_RECOGNITION = "interval_recognition"
    CHORD_QUALITY = "chord_quality"
    CHORD_TYPE = "chord_type"
    SCALE_TYPE = "scale_type"
    CHORD_PROGRESSION = "chord_progression"
    MELODIC_DICTATION = "melodic_dictation"


class Difficulty(Enum):
    """Difficulty levels for exercises."""
    BEGINNER = "beginner"
    INTERMEDIATE = "intermediate"
    ADVANCED = "advanced"


@dataclass
class ExerciseQuestion:
    """A single exercise question."""
    id: str
    type: ExerciseType
    difficulty: Difficulty
    question_text: str
    correct_answer: str
    options: List[str]
    audio_data: Optional[Dict] = None
    explanation: Optional[str] = None


@dataclass
class ExerciseResult:
    """Result of an exercise attempt."""
    question_id: str
    user_answer: str
    correct: bool
    score: int
    feedback: str


class EarTrainingEngine:
    """Main engine for generating ear training exercises."""

    # Note names for different difficulty levels
    NOTE_POOLS = {
        Difficulty.BEGINNER: ['C', 'D', 'E', 'F', 'G', 'A', 'B'],
        Difficulty.INTERMEDIATE: ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'],
        Difficulty.ADVANCED: ['C', 'C#', 'Db', 'D', 'D#', 'Eb', 'E', 'F', 'F#', 'Gb', 'G', 'G#', 'Ab', 'A', 'A#', 'Bb', 'B'],
    }

    # Interval pools (semitones, name)
    INTERVAL_POOLS = {
        Difficulty.BEGINNER: [
            (0, 'Unison'), (2, 'Major 2nd'), (4, 'Major 3rd'), (5, 'Perfect 4th'),
            (7, 'Perfect 5th'), (9, 'Major 6th'), (11, 'Major 7th'), (12, 'Octave')
        ],
        Difficulty.INTERMEDIATE: [
            (0, 'Unison'), (1, 'Minor 2nd'), (2, 'Major 2nd'), (3, 'Minor 3rd'),
            (4, 'Major 3rd'), (5, 'Perfect 4th'), (6, 'Tritone'), (7, 'Perfect 5th'),
            (8, 'Minor 6th'), (9, 'Major 6th'), (10, 'Minor 7th'), (11, 'Major 7th'), (12, 'Octave')
        ],
        Difficulty.ADVANCED: [
            (0, 'Unison'), (1, 'Minor 2nd'), (2, 'Major 2nd'), (3, 'Minor 3rd'),
            (4, 'Major 3rd'), (5, 'Perfect 4th'), (6, 'Tritone'), (7, 'Perfect 5th'),
            (8, 'Minor 6th'), (9, 'Major 6th'), (10, 'Minor 7th'), (11, 'Major 7th'),
            (12, 'Octave'), (13, 'Minor 9th'), (14, 'Major 9th'), (15, 'Minor 10th'),
            (16, 'Major 10th'), (17, 'Perfect 11th'), (18, 'Augmented 11th'),
            (19, 'Perfect 12th'), (20, 'Minor 13th'), (21, 'Major 13th'), (22, 'Minor 14th'),
            (23, 'Major 14th'), (24, 'Double Octave')
        ],
    }

    # Chord quality pools - only use qualities that exist in CHORD_INTERVALS
    CHORD_QUALITY_POOLS = {
        Difficulty.BEGINNER: ['maj', 'min', 'dim', 'aug', 'sus2', 'sus4'],
        Difficulty.INTERMEDIATE: ['maj', 'min', 'dim', 'aug', 'dom7', 'maj7', 'min7', 'sus2', 'sus4'],
        Difficulty.ADVANCED: ['maj', 'min', 'dim', 'aug', 'dom7', 'maj7', 'min7', 'dim7', 'sus2', 'sus4',
                              'dom9', 'min9', 'maj9', 'min11', 'min13', '6', 'min6', 'maj7b5', '7sus4'],
    }

    # Scale type pools
    SCALE_TYPE_POOLS = {
        Difficulty.BEGINNER: ['major', 'minor', 'pentatonic_major', 'pentatonic_minor'],
        Difficulty.INTERMEDIATE: ['major', 'minor', 'minor_harmonic', 'minor_melodic',
                                   'dorian', 'phrygian', 'lydian', 'mixolydian', 'locrian',
                                   'pentatonic_major', 'pentatonic_minor', 'blues_minor'],
        Difficulty.ADVANCED: ['major', 'minor', 'minor_harmonic', 'minor_melodic',
                               'dorian', 'phrygian', 'lydian', 'mixolydian', 'locrian',
                               'pentatonic_major', 'pentatonic_minor', 'blues_minor',
                               'whole_tone', 'chromatic', 'diminished', 'augmented',
                               'spanish_phrygian', 'hungarian_minor', 'persian', 'enigmatic'],
    }

    def __init__(self, difficulty: Difficulty = Difficulty.BEGINNER):
        self.difficulty = difficulty
        self.question_counter = 0

    def _next_id(self) -> str:
        self.question_counter += 1
        return f"ex_{self.question_counter}"

    def generate_note_recognition(self, num_notes: int = 1, num_options: int = 4) -> ExerciseQuestion:
        """Generate a note recognition exercise."""
        pool = self.NOTE_POOLS[self.difficulty]
        
        # Generate target note(s)
        target_notes = [random.choice(pool) for _ in range(num_notes)]
        correct = ' '.join(target_notes)
        
        # Generate options
        options = set([correct])
        while len(options) < num_options:
            if num_notes == 1:
                options.add(random.choice(pool))
            else:
                opts = [random.choice(pool) for _ in range(num_notes)]
                options.add(' '.join(opts))
        
        options_list = list(options)
        random.shuffle(options_list)
        
        question_text = f"Identify the note{'s' if num_notes > 1 else ''} played"
        
        return ExerciseQuestion(
            id=self._next_id(),
            type=ExerciseType.NOTE_RECOGNITION,
            difficulty=self.difficulty,
            question_text=question_text,
            correct_answer=correct,
            options=options_list,
            audio_data={
                'notes': target_notes,
                'octave': 4,
                'duration': 1.0
            },
            explanation=f"The note{'s' if num_notes > 1 else ''} played {'were' if num_notes > 1 else 'was'} {correct}."
        )

    def generate_interval_recognition(self, num_options: int = 4) -> ExerciseQuestion:
        """Generate an interval recognition exercise."""
        pool = self.INTERVAL_POOLS[self.difficulty]
        
        # Pick a random interval
        semitones, interval_name = random.choice(pool)
        root = random.choice(self.NOTE_POOLS[self.difficulty])
        
        correct = interval_name
        options = set([correct])
        
        while len(options) < num_options:
            _, other_name = random.choice(pool)
            options.add(other_name)
        
        options_list = list(options)
        random.shuffle(options_list)
        
        # Calculate the second note for audio
        root_note = Note(root + '4')
        second_semitone = (root_note.semitone + semitones) % 12
        # Get note name without octave, then add octave 4 explicitly
        second_note_name = Note.from_semitone(second_semitone).name
        # Ensure format is like "C#4" not "C#44"
        if second_note_name[-1].isdigit():
            second_note = second_note_name[:-1] + '4'
        else:
            second_note = second_note_name + '4'
        
        question_text = f"Identify the interval from {root} to {second_note[:-1]}"
        
        return ExerciseQuestion(
            id=self._next_id(),
            type=ExerciseType.INTERVAL_RECOGNITION,
            difficulty=self.difficulty,
            question_text=question_text,
            correct_answer=correct,
            options=options_list,
            audio_data={
                'notes': [root + '4', second_note],
                'simultaneous': False,
                'duration': 1.0
            },
            explanation=f"The interval is a {interval_name} ({semitones} semitones)."
        )

    def generate_chord_quality(self, num_options: int = 4) -> ExerciseQuestion:
        """Generate a chord quality recognition exercise."""
        pool = self.CHORD_QUALITY_POOLS[self.difficulty]
        root = random.choice(self.NOTE_POOLS[self.difficulty])
        quality = random.choice(pool)
        
        chord = Chord(root, quality)
        correct = f"{root}{quality}"
        
        options = set([correct])
        while len(options) < num_options:
            other_quality = random.choice(pool)
            options.add(f"{root}{other_quality}")
        
        options_list = list(options)
        random.shuffle(options_list)
        
        question_text = f"Identify the chord quality for root {root}"
        
        return ExerciseQuestion(
            id=self._next_id(),
            type=ExerciseType.CHORD_QUALITY,
            difficulty=self.difficulty,
            question_text=question_text,
            correct_answer=correct,
            options=options_list,
            audio_data={
                'notes': [n.name for n in chord.notes],
                'simultaneous': True,
                'duration': 2.0
            },
            explanation=f"The chord is {chord.name} ({quality}). Notes: {', '.join(chord.note_names)}."
        )

    def generate_chord_type(self, num_options: int = 4) -> ExerciseQuestion:
        """Generate a chord type recognition exercise (root + quality)."""
        pool = self.CHORD_QUALITY_POOLS[self.difficulty]
        root = random.choice(self.NOTE_POOLS[self.difficulty])
        quality = random.choice(pool)
        
        chord = Chord(root, quality)
        correct = chord.name
        
        options = set([correct])
        while len(options) < num_options:
            other_root = random.choice(self.NOTE_POOLS[self.difficulty])
            other_quality = random.choice(pool)
            other_chord = Chord(other_root, other_quality)
            options.add(other_chord.name)
        
        options_list = list(options)
        random.shuffle(options_list)
        
        question_text = "Identify the chord played"
        
        return ExerciseQuestion(
            id=self._next_id(),
            type=ExerciseType.CHORD_TYPE,
            difficulty=self.difficulty,
            question_text=question_text,
            correct_answer=correct,
            options=options_list,
            audio_data={
                'notes': [n.name for n in chord.notes],
                'simultaneous': True,
                'duration': 2.0
            },
            explanation=f"The chord is {chord.name}. Notes: {', '.join(chord.note_names)}."
        )

    def generate_scale_type(self, num_options: int = 4) -> ExerciseQuestion:
        """Generate a scale type recognition exercise."""
        pool = self.SCALE_TYPE_POOLS[self.difficulty]
        root = random.choice(self.NOTE_POOLS[self.difficulty])
        scale_type = random.choice(pool)
        
        scale = Scale(root, scale_type)
        correct = f"{root} {scale_type}"
        
        options = set([correct])
        while len(options) < num_options:
            other_root = random.choice(self.NOTE_POOLS[self.difficulty])
            other_type = random.choice(pool)
            options.add(f"{other_root} {other_type}")
        
        options_list = list(options)
        random.shuffle(options_list)
        
        question_text = "Identify the scale played"
        
        return ExerciseQuestion(
            id=self._next_id(),
            type=ExerciseType.SCALE_TYPE,
            difficulty=self.difficulty,
            question_text=question_text,
            correct_answer=correct,
            options=options_list,
            audio_data={
                'notes': [n.name for n in scale.notes],
                'simultaneous': False,
                'duration': 0.5
            },
            explanation=f"The scale is {scale.name}. Notes: {', '.join(scale.note_names)}."
        )

    def generate_melodic_dictation(self, length: int = 4, num_options: int = 3) -> ExerciseQuestion:
        """Generate a melodic dictation exercise."""
        pool = self.NOTE_POOLS[self.difficulty]
        
        # Generate a melody
        melody = [random.choice(pool) for _ in range(length)]
        correct = ' '.join(melody)
        
        options = set([correct])
        while len(options) < num_options:
            other_melody = [random.choice(pool) for _ in range(length)]
            options.add(' '.join(other_melody))
        
        options_list = list(options)
        random.shuffle(options_list)
        
        question_text = f"Identify the {length}-note melody played"
        
        return ExerciseQuestion(
            id=self._next_id(),
            type=ExerciseType.MELODIC_DICTATION,
            difficulty=self.difficulty,
            question_text=question_text,
            correct_answer=correct,
            options=options_list,
            audio_data={
                'notes': [n + '4' for n in melody],
                'simultaneous': False,
                'duration': 0.5
            },
            explanation=f"The melody is: {correct}."
        )

    def generate_exercise(self, exercise_type: ExerciseType, **kwargs) -> ExerciseQuestion:
        """Generate an exercise of the specified type."""
        generators = {
            ExerciseType.NOTE_RECOGNITION: self.generate_note_recognition,
            ExerciseType.INTERVAL_RECOGNITION: self.generate_interval_recognition,
            ExerciseType.CHORD_QUALITY: self.generate_chord_quality,
            ExerciseType.CHORD_TYPE: self.generate_chord_type,
            ExerciseType.SCALE_TYPE: self.generate_scale_type,
            ExerciseType.MELODIC_DICTATION: self.generate_melodic_dictation,
        }
        
        if exercise_type not in generators:
            raise ValueError(f"Unknown exercise type: {exercise_type}")
        
        return generators[exercise_type](**kwargs)

    def generate_session(self, count: int = 10, types: Optional[List[ExerciseType]] = None) -> List[ExerciseQuestion]:
        """Generate a session of mixed exercises."""
        if types is None:
            types = [
                ExerciseType.NOTE_RECOGNITION,
                ExerciseType.INTERVAL_RECOGNITION,
                ExerciseType.CHORD_QUALITY,
                ExerciseType.CHORD_TYPE,
                ExerciseType.SCALE_TYPE,
                ExerciseType.MELODIC_DICTATION,
            ]
        
        session = []
        for _ in range(count):
            ex_type = random.choice(types)
            if ex_type == ExerciseType.NOTE_RECOGNITION:
                num_notes = 1 if self.difficulty == Difficulty.BEGINNER else random.randint(1, 3)
                session.append(self.generate_note_recognition(num_notes=num_notes))
            elif ex_type == ExerciseType.MELODIC_DICTATION:
                length = 3 if self.difficulty == Difficulty.BEGINNER else random.randint(3, 6)
                session.append(self.generate_melodic_dictation(length=length))
            else:
                session.append(self.generate_exercise(ex_type))
        
        return session


class EarTrainingSession:
    """Manages an ear training session with scoring."""

    def __init__(self, engine: EarTrainingEngine, questions: List[ExerciseQuestion]):
        self.engine = engine
        self.questions = questions
        self.current_index = 0
        self.results: List[ExerciseResult] = []
        self.score = 0
        self.max_score = len(questions) * 100

    def get_current_question(self) -> Optional[ExerciseQuestion]:
        if self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None

    def submit_answer(self, user_answer: str) -> ExerciseResult:
        question = self.get_current_question()
        if not question:
            raise ValueError("No active question")

        correct = user_answer == question.correct_answer
        points = 100 if correct else 0
        self.score += points
        
        feedback = "Correct!" if correct else f"Wrong. The answer was: {question.correct_answer}"
        if question.explanation:
            feedback += f" {question.explanation}"

        result = ExerciseResult(
            question_id=question.id,
            user_answer=user_answer,
            correct=correct,
            score=points,
            feedback=feedback
        )
        
        self.results.append(result)
        self.current_index += 1
        
        return result

    def is_complete(self) -> bool:
        return self.current_index >= len(self.questions)

    def get_summary(self) -> Dict[str, Any]:
        correct_count = sum(1 for r in self.results if r.correct)
        total = len(self.results)
        
        return {
            'total_questions': total,
            'correct': correct_count,
            'incorrect': total - correct_count,
            'score': self.score,
            'max_score': self.max_score,
            'percentage': (self.score / self.max_score * 100) if self.max_score > 0 else 0,
            'results': [
                {
                    'question_id': r.question_id,
                    'user_answer': r.user_answer,
                    'correct': r.correct,
                    'score': r.score,
                    'feedback': r.feedback
                }
                for r in self.results
            ]
        }