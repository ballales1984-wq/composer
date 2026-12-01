"""
Ear Training API Blueprint
REST API endpoints for ear training exercises.
"""

from flask import Blueprint, jsonify, request
from music_engine.core.ear_training import (
    EarTrainingEngine, EarTrainingSession, ExerciseType, Difficulty
)

bp = Blueprint('ear_training', __name__, url_prefix='/api/ear-training')


# Store active sessions (in production, use Redis or database)
active_sessions: dict = {}


@bp.route('/types', methods=['GET'])
def get_exercise_types():
    """Get available exercise types."""
    types = [
        {
            'id': ex_type.value,
            'name': ex_type.name.replace('_', ' ').title(),
            'description': _get_type_description(ex_type)
        }
        for ex_type in ExerciseType
    ]
    return jsonify({
        'success': True,
        'types': types
    })


@bp.route('/difficulties', methods=['GET'])
def get_difficulties():
    """Get available difficulty levels."""
    difficulties = [
        {
            'id': diff.value,
            'name': diff.name.title(),
            'description': _get_difficulty_description(diff)
        }
        for diff in Difficulty
    ]
    return jsonify({
        'success': True,
        'difficulties': difficulties
    })


@bp.route('/exercise', methods=['POST'])
def generate_exercise():
    """Generate a single exercise."""
    data = request.get_json() or {}
    
    exercise_type_str = data.get('type', 'note_recognition')
    difficulty_str = data.get('difficulty', 'beginner')
    
    try:
        exercise_type = ExerciseType(exercise_type_str)
        difficulty = Difficulty(difficulty_str)
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': f'Invalid parameter: {str(e)}'
        }), 400
    
    engine = EarTrainingEngine(difficulty)
    
    # Additional parameters
    kwargs = {}
    if exercise_type == ExerciseType.NOTE_RECOGNITION:
        kwargs['num_notes'] = data.get('num_notes', 1)
        kwargs['num_options'] = data.get('num_options', 4)
    elif exercise_type == ExerciseType.MELODIC_DICTATION:
        kwargs['length'] = data.get('length', 4)
        kwargs['num_options'] = data.get('num_options', 3)
    else:
        kwargs['num_options'] = data.get('num_options', 4)
    
    try:
        question = engine.generate_exercise(exercise_type, **kwargs)
        
        return jsonify({
            'success': True,
            'question': {
                'id': question.id,
                'type': question.type.value,
                'difficulty': question.difficulty.value,
                'question_text': question.question_text,
                'options': question.options,
                'audio_data': question.audio_data,
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500


@bp.route('/session/start', methods=['POST'])
def start_session():
    """Start a new ear training session."""
    data = request.get_json() or {}
    
    difficulty_str = data.get('difficulty', 'beginner')
    count = data.get('count', 10)
    types_str = data.get('types', None)
    
    try:
        difficulty = Difficulty(difficulty_str)
    except ValueError:
        return jsonify({
            'success': False,
            'error': 'Invalid difficulty'
        }), 400
    
    types = None
    if types_str:
        try:
            types = [ExerciseType(t) for t in types_str]
        except ValueError:
            return jsonify({
                'success': False,
                'error': 'Invalid exercise type'
            }), 400
    
    engine = EarTrainingEngine(difficulty)
    questions = engine.generate_session(count, types)
    
    session = EarTrainingSession(engine, questions)
    session_id = f"session_{len(active_sessions) + 1}"
    active_sessions[session_id] = session
    
    first_question = session.get_current_question()
    
    return jsonify({
        'success': True,
        'session_id': session_id,
        'total_questions': len(questions),
        'current_question': {
            'id': first_question.id,
            'type': first_question.type.value,
            'question_text': first_question.question_text,
            'options': first_question.options,
            'audio_data': first_question.audio_data,
        } if first_question else None
    })


@bp.route('/session/<session_id>/answer', methods=['POST'])
def submit_answer(session_id):
    """Submit an answer for the current question."""
    if session_id not in active_sessions:
        return jsonify({
            'success': False,
            'error': 'Session not found'
        }), 404
    
    session = active_sessions[session_id]
    data = request.get_json() or {}
    user_answer = data.get('answer', '')
    
    if session.is_complete():
        return jsonify({
            'success': False,
            'error': 'Session already complete'
        }), 400
    
    result = session.submit_answer(user_answer)
    
    next_question = session.get_current_question()
    
    return jsonify({
        'success': True,
        'result': {
            'correct': result.correct,
            'score': result.score,
            'feedback': result.feedback,
        },
        'next_question': {
            'id': next_question.id,
            'type': next_question.type.value,
            'question_text': next_question.question_text,
            'options': next_question.options,
            'audio_data': next_question.audio_data,
        } if next_question else None,
        'progress': {
            'current': session.current_index,
            'total': len(session.questions),
        }
    })


@bp.route('/session/<session_id>/summary', methods=['GET'])
def get_session_summary(session_id):
    """Get session summary."""
    if session_id not in active_sessions:
        return jsonify({
            'success': False,
            'error': 'Session not found'
        }), 404
    
    session = active_sessions[session_id]
    summary = session.get_summary()
    
    return jsonify({
        'success': True,
        'summary': summary
    })


@bp.route('/session/<session_id>', methods=['DELETE'])
def end_session(session_id):
    """End and clean up a session."""
    if session_id in active_sessions:
        del active_sessions[session_id]
        return jsonify({'success': True, 'message': 'Session ended'})
    return jsonify({'success': False, 'error': 'Session not found'}), 404


def _get_type_description(ex_type: ExerciseType) -> str:
    descriptions = {
        ExerciseType.NOTE_RECOGNITION: 'Identify single notes or note sequences played',
        ExerciseType.INTERVAL_RECOGNITION: 'Identify the interval between two notes',
        ExerciseType.CHORD_QUALITY: 'Identify the quality of a chord (major, minor, etc.)',
        ExerciseType.CHORD_TYPE: 'Identify the full chord (root + quality)',
        ExerciseType.SCALE_TYPE: 'Identify the scale type being played',
        ExerciseType.CHORD_PROGRESSION: 'Identify the chord progression',
        ExerciseType.MELODIC_DICTATION: 'Write down the melody played',
    }
    return descriptions.get(ex_type, '')


def _get_difficulty_description(diff: Difficulty) -> str:
    descriptions = {
        Difficulty.BEGINNER: 'Natural notes only, basic intervals and chords',
        Difficulty.INTERMEDIATE: 'All 12 notes, common intervals and 7th chords',
        Difficulty.ADVANCED: 'All notes with enharmonics, extended intervals and chords',
    }
    return descriptions.get(diff, '')