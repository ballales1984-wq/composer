"""
Scales API Blueprint
REST API endpoints for scale operations.
"""
from flask import Blueprint, jsonify, request
from flasgger import swag_from
from music_engine.models import Scale
from music_engine.api.schemas import (
    ScaleRequest, ScaleTransposeRequest
)

# Blueprint name
BLUEPRINT_NAME = 'scales'

bp = Blueprint('scales', __name__, url_prefix='/api/scales')


@bp.route('', methods=['GET'])
@swag_from({
    'tags': ['Scales'],
    'summary': 'Get a musical scale',
    'description': 'Returns a scale with notes, intervals, and degrees for the given root and scale type.',
    'parameters': [
        {
            'name': 'root',
            'in': 'query',
            'type': 'string',
            'default': 'C',
            'description': 'Root note (e.g., C, F#, Bb)',
            'pattern': '^[A-G](#|b)?$'
        },
        {
            'name': 'type',
            'in': 'query',
            'type': 'string',
            'default': 'major',
            'description': 'Scale type',
            'enum': ['major', 'minor', 'minor_harmonic', 'minor_melodic', 'dorian', 'phrygian', 'lydian', 'mixolydian', 'locrian', 'pentatonic_major', 'pentatonic_minor', 'blues_minor', 'whole_tone', 'chromatic', 'diminished']
        },
        {
            'name': 'octaves',
            'in': 'query',
            'type': 'integer',
            'default': 1,
            'minimum': 1,
            'maximum': 4,
            'description': 'Number of octaves'
        }
    ],
    'responses': {
        '200': {
            'description': 'Scale data',
            'schema': {'$ref': '#/definitions/ScaleResponse'}
        },
        '400': {
            'description': 'Invalid input',
            'schema': {'$ref': '#/definitions/ErrorResponse'}
        }
    }
})
def get_scale():
    """Get a musical scale by root, type, and octaves."""
    root = request.args.get('root', 'C')
    scale_type = request.args.get('type', 'major')
    octaves = int(request.args.get('octaves', 1))

    try:
        # Validate with Pydantic
        validated = ScaleRequest(root=root, type=scale_type, octaves=octaves)

        scale = Scale(validated.root, validated.type, validated.octaves)

        # Generate degrees data
        degrees = {}
        for i, note in enumerate(scale.notes[:7]):
            degrees[str(i + 1)] = note.name

        # Format intervals as strings
        intervals = [str(i) for i in scale.intervals]

        return jsonify({
            'success': True,
            'scale': {
                'root': scale.root.name,
                'type': scale.scale_type,
                'name': scale.name,
                'notes': [n.name for n in scale.notes],
                'intervals': intervals,
                'degrees': degrees,
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@bp.route('/list', methods=['GET'])
@swag_from({
    'tags': ['Scales'],
    'summary': 'List all available scale types',
    'description': 'Returns a list of all supported scale types with their interval patterns.',
    'responses': {
        '200': {
            'description': 'List of scale types',
            'schema': {'$ref': '#/definitions/ScaleListResponse'}
        }
    }
})
def list_scale_types():
    """List all available scale types with their intervals."""
    scale_types = [
        {'id': 'major', 'name': 'Major', 'intervals': [0, 2, 4, 5, 7, 9, 11]},
        {'id': 'minor_natural', 'name': 'Natural Minor', 'intervals': [0, 2, 3, 5, 7, 8, 10]},
        {'id': 'minor_harmonic', 'name': 'Harmonic Minor', 'intervals': [0, 2, 3, 5, 7, 8, 11]},
        {'id': 'minor_melodic', 'name': 'Melodic Minor', 'intervals': [0, 2, 3, 5, 7, 9, 11]},
        {'id': 'dorian', 'name': 'Dorian', 'intervals': [0, 2, 3, 5, 7, 9, 10]},
        {'id': 'phrygian', 'name': 'Phrygian', 'intervals': [0, 1, 3, 5, 7, 8, 10]},
        {'id': 'lydian', 'name': 'Lydian', 'intervals': [0, 2, 4, 6, 7, 9, 11]},
        {'id': 'mixolydian', 'name': 'Mixolydian', 'intervals': [0, 2, 4, 5, 7, 9, 10]},
        {'id': 'locrian', 'name': 'Locrian', 'intervals': [0, 1, 3, 5, 6, 8, 10]},
        {'id': 'pentatonic_major', 'name': 'Major Pentatonic', 'intervals': [0, 2, 4, 7, 9]},
        {'id': 'pentatonic_minor', 'name': 'Minor Pentatonic', 'intervals': [0, 3, 5, 7, 10]},
        {'id': 'blues_minor', 'name': 'Minor Blues', 'intervals': [0, 3, 5, 6, 7, 10]},
        {'id': 'whole_tone', 'name': 'Whole Tone', 'intervals': [0, 2, 4, 6, 8, 10]},
        {'id': 'chromatic', 'name': 'Chromatic', 'intervals': [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]},
        {'id': 'diminished', 'name': 'Diminished', 'intervals': [0, 2, 3, 5, 6, 8, 9, 11]},
    ]
    return jsonify({'success': True, 'scale_types': scale_types})


@bp.route('/transpose', methods=['POST'])
@swag_from({
    'tags': ['Scales'],
    'summary': 'Transpose a scale',
    'description': 'Transposes a scale by the specified number of semitones.',
    'parameters': [
        {
            'name': 'body',
            'in': 'body',
            'required': True,
            'schema': {'$ref': '#/definitions/ScaleTransposeRequest'}
        }
    ],
    'responses': {
        '200': {
            'description': 'Transposed scale',
            'schema': {'$ref': '#/definitions/ScaleResponse'}
        },
        '400': {
            'description': 'Invalid input',
            'schema': {'$ref': '#/definitions/ErrorResponse'}
        }
    }
})
def transpose_scale():
    """Transpose a scale by semitones."""
    data = request.get_json()
    root = data.get('root', 'C')
    scale_type = data.get('type', 'major')
    semitones = data.get('semitones', 0)

    try:
        # Validate with Pydantic
        validated = ScaleTransposeRequest(root=root, type=scale_type, semitones=semitones)

        scale = Scale(validated.root, validated.type)
        transposed = scale.transpose(validated.semitones)

        return jsonify({
            'success': True,
            'original': {'root': scale.root.name, 'notes': [n.name for n in scale.notes]},
            'transposed': {'root': transposed.root.name, 'notes': [n.name for n in transposed.notes]}
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400


@bp.route('/chords', methods=['GET'])
@swag_from({
    'tags': ['Scales'],
    'summary': 'Get diatonic chords for a scale',
    'description': 'Returns the diatonic triads for each degree of the specified scale.',
    'parameters': [
        {
            'name': 'root',
            'in': 'query',
            'type': 'string',
            'default': 'C',
            'description': 'Root note (e.g., C, F#, Bb)',
            'pattern': '^[A-G](#|b)?$'
        },
        {
            'name': 'type',
            'in': 'query',
            'type': 'string',
            'default': 'major',
            'description': 'Scale type',
            'enum': ['major', 'minor', 'minor_harmonic', 'minor_melodic', 'dorian', 'phrygian', 'lydian', 'mixolydian', 'locrian', 'pentatonic_major', 'pentatonic_minor', 'blues_minor', 'whole_tone', 'chromatic', 'diminished']
        }
    ],
    'responses': {
        '200': {
            'description': 'Diatonic chords for the scale',
            'schema': {'$ref': '#/definitions/ScaleResponse'}
        },
        '400': {
            'description': 'Invalid input',
            'schema': {'$ref': '#/definitions/ErrorResponse'}
        }
    }
})
def get_scale_chords():
    """Get diatonic chords for a scale."""
    root = request.args.get('root', 'C')
    scale_type = request.args.get('type', 'major')

    try:
        # Validate with Pydantic
        validated = ScaleRequest(root=root, type=scale_type, octaves=1)

        scale = Scale(validated.root, validated.type)
        chords = []
        for degree in range(1, 8):
            try:
                triad = scale.get_triad(degree)
                chords.append({
                    'degree': degree,
                    'chord': triad.name,
                    'quality': triad.quality,
                    'notes': [n.name for n in triad.notes],
                })
            except Exception:
                pass
        return jsonify({'success': True, 'scale': scale.name, 'chords': chords})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 400
