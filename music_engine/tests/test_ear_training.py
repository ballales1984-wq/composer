"""
Tests for Ear Training module.
"""
import pytest
from music_engine.core.ear_training import (
    EarTrainingEngine, EarTrainingSession,
    ExerciseType, Difficulty, ExerciseQuestion, ExerciseResult
)


class TestEarTrainingEngine:
    """Tests for EarTrainingEngine."""

    def test_engine_creation(self):
        """Test engine creation with different difficulties."""
        for diff in Difficulty:
            engine = EarTrainingEngine(diff)
            assert engine.difficulty == diff

    def test_note_recognition_beginner(self):
        """Test note recognition exercise generation."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        question = engine.generate_note_recognition(num_notes=1, num_options=4)
        
        assert isinstance(question, ExerciseQuestion)
        assert question.type == ExerciseType.NOTE_RECOGNITION
        assert question.difficulty == Difficulty.BEGINNER
        assert len(question.options) == 4
        assert question.correct_answer in question.options
        assert question.audio_data is not None

    def test_note_recognition_multiple_notes(self):
        """Test note recognition with multiple notes."""
        engine = EarTrainingEngine(Difficulty.INTERMEDIATE)
        question = engine.generate_note_recognition(num_notes=3, num_options=4)
        
        assert len(question.correct_answer.split()) == 3
        assert len(question.options) == 4

    def test_interval_recognition(self):
        """Test interval recognition exercise generation."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        question = engine.generate_interval_recognition(num_options=4)
        
        assert question.type == ExerciseType.INTERVAL_RECOGNITION
        assert len(question.options) == 4
        assert question.correct_answer in question.options
        assert question.audio_data is not None
        assert 'notes' in question.audio_data
        assert 'simultaneous' in question.audio_data

    def test_chord_quality(self):
        """Test chord quality recognition exercise generation."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        question = engine.generate_chord_quality(num_options=4)
        
        assert question.type == ExerciseType.CHORD_QUALITY
        assert len(question.options) == 4
        assert question.correct_answer in question.options
        assert question.audio_data['simultaneous'] is True

    def test_chord_type(self):
        """Test chord type recognition exercise generation."""
        engine = EarTrainingEngine(Difficulty.INTERMEDIATE)
        question = engine.generate_chord_type(num_options=4)
        
        assert question.type == ExerciseType.CHORD_TYPE
        assert len(question.options) == 4
        assert question.correct_answer in question.options

    def test_scale_type(self):
        """Test scale type recognition exercise generation."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        question = engine.generate_scale_type(num_options=4)
        
        assert question.type == ExerciseType.SCALE_TYPE
        assert len(question.options) == 4
        assert question.correct_answer in question.options
        assert question.audio_data['simultaneous'] is False

    def test_melodic_dictation(self):
        """Test melodic dictation exercise generation."""
        engine = EarTrainingEngine(Difficulty.INTERMEDIATE)
        question = engine.generate_melodic_dictation(length=4, num_options=3)
        
        assert question.type == ExerciseType.MELODIC_DICTATION
        assert len(question.options) == 3
        assert question.correct_answer in question.options
        assert len(question.correct_answer.split()) == 4

    def test_generate_exercise_dispatch(self):
        """Test generate_exercise dispatches to correct method."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        
        for ex_type in ExerciseType:
            if ex_type == ExerciseType.CHORD_PROGRESSION:
                continue  # Not implemented yet
            question = engine.generate_exercise(ex_type)
            assert question.type == ex_type

    def test_generate_session(self):
        """Test session generation with mixed exercises."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=10)
        
        assert len(questions) == 10
        assert all(isinstance(q, ExerciseQuestion) for q in questions)

    def test_generate_session_custom_types(self):
        """Test session generation with custom exercise types."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        types = [ExerciseType.NOTE_RECOGNITION, ExerciseType.INTERVAL_RECOGNITION]
        questions = engine.generate_session(count=6, types=types)
        
        assert len(questions) == 6
        assert all(q.type in types for q in questions)


class TestEarTrainingSession:
    """Tests for EarTrainingSession."""

    def test_session_creation(self):
        """Test session creation and initial state."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=5)
        session = EarTrainingSession(engine, questions)
        
        assert session.current_index == 0
        assert len(session.questions) == 5
        assert session.score == 0
        assert not session.is_complete()

    def test_get_current_question(self):
        """Test getting current question."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=3)
        session = EarTrainingSession(engine, questions)
        
        q1 = session.get_current_question()
        assert q1 == questions[0]
        
        session.submit_answer(q1.correct_answer)
        q2 = session.get_current_question()
        assert q2 == questions[1]

    def test_submit_correct_answer(self):
        """Test submitting a correct answer."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=3)
        session = EarTrainingSession(engine, questions)
        
        question = session.get_current_question()
        result = session.submit_answer(question.correct_answer)
        
        assert result.correct is True
        assert result.score == 100
        assert session.score == 100

    def test_submit_incorrect_answer(self):
        """Test submitting an incorrect answer."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=3)
        session = EarTrainingSession(engine, questions)
        
        question = session.get_current_question()
        wrong_answer = [opt for opt in question.options if opt != question.correct_answer][0]
        result = session.submit_answer(wrong_answer)
        
        assert result.correct is False
        assert result.score == 0
        assert session.score == 0

    def test_session_completion(self):
        """Test session completion after all questions."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=2)
        session = EarTrainingSession(engine, questions)
        
        # Answer both questions
        for q in questions:
            session.submit_answer(q.correct_answer)
        
        assert session.is_complete()
        assert session.current_index == 2

    def test_get_summary(self):
        """Test session summary generation."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=3)
        session = EarTrainingSession(engine, questions)
        
        # Answer: correct, incorrect, correct
        session.submit_answer(questions[0].correct_answer)
        wrong = [opt for opt in questions[1].options if opt != questions[1].correct_answer][0]
        session.submit_answer(wrong)
        session.submit_answer(questions[2].correct_answer)
        
        summary = session.get_summary()
        
        assert summary['total_questions'] == 3
        assert summary['correct'] == 2
        assert summary['incorrect'] == 1
        assert summary['score'] == 200
        assert summary['max_score'] == 300
        assert summary['percentage'] == pytest.approx(66.67, rel=0.01)

    def test_submit_after_complete(self):
        """Test submitting answer after session complete raises error."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        questions = engine.generate_session(count=1)
        session = EarTrainingSession(engine, questions)
        
        session.submit_answer(questions[0].correct_answer)
        
        with pytest.raises(ValueError):
            session.submit_answer('C')


class TestExerciseEnums:
    """Tests for ExerciseType and Difficulty enums."""

    def test_exercise_type_values(self):
        """Test ExerciseType enum values."""
        assert ExerciseType.NOTE_RECOGNITION.value == 'note_recognition'
        assert ExerciseType.INTERVAL_RECOGNITION.value == 'interval_recognition'
        assert ExerciseType.CHORD_QUALITY.value == 'chord_quality'
        assert ExerciseType.CHORD_TYPE.value == 'chord_type'
        assert ExerciseType.SCALE_TYPE.value == 'scale_type'
        assert ExerciseType.MELODIC_DICTATION.value == 'melodic_dictation'

    def test_difficulty_values(self):
        """Test Difficulty enum values."""
        assert Difficulty.BEGINNER.value == 'beginner'
        assert Difficulty.INTERMEDIATE.value == 'intermediate'
        assert Difficulty.ADVANCED.value == 'advanced'

    def test_difficulty_note_pools(self):
        """Test that difficulty levels have different note pools."""
        engine = EarTrainingEngine(Difficulty.BEGINNER)
        beginner_notes = engine.NOTE_POOLS[Difficulty.BEGINNER]
        intermediate_notes = engine.NOTE_POOLS[Difficulty.INTERMEDIATE]
        advanced_notes = engine.NOTE_POOLS[Difficulty.ADVANCED]
        
        assert len(beginner_notes) == 7  # Natural notes only
        assert len(intermediate_notes) == 12  # All chromatic with sharps
        assert len(advanced_notes) == 17  # With enharmonic equivalents


if __name__ == '__main__':
    pytest.main([__file__, '-v'])