"""
Swagger/OpenAPI configuration for the Music Theory Engine API.
"""
from flasgger import Swagger

SWAGGER_TEMPLATE = {
    "swagger": "2.0",
    "info": {
        "title": "Music Theory Engine API",
        "description": "A comprehensive REST API for music theory operations including scales, chords, progressions, analysis, and more.",
        "version": "1.0.0",
        "contact": {
            "name": "Music Theory Engine Team",
            "email": "music.engine@example.com"
        },
        "license": {
            "name": "MIT",
            "url": "https://opensource.org/licenses/MIT"
        }
    },
    "host": "localhost:5000",
    "basePath": "/",
    "schemes": ["http", "https"],
    "consumes": ["application/json"],
    "produces": ["application/json"],
    "tags": [
        {
            "name": "Scales",
            "description": "Scale operations - building, transposing, listing types, getting chords in scale"
        },
        {
            "name": "Chords",
            "description": "Chord operations - building, inversions, voicings, positions on fretboard, playback"
        },
        {
            "name": "Progressions",
            "description": "Chord progression operations - creation, analysis, Roman numeral conversion"
        },
        {
            "name": "Circle of Fifths",
            "description": "Circle of fifths operations - key relationships, modulation"
        },
        {
            "name": "MIDI",
            "description": "MIDI generation and export"
        },
        {
            "name": "Analysis",
            "description": "Music analysis operations"
        },
        {
            "name": "Orchestrator",
            "description": "AI-powered music generation and orchestration"
        },
        {
            "name": "Ear Training",
            "description": "Ear training exercises for note, interval, chord, and scale recognition"
        },
        {
            "name": "Health",
            "description": "Health check endpoint"
        }
    ],
    "securityDefinitions": {
        "ApiKeyAuth": {
            "type": "apiKey",
            "name": "X-API-Key",
            "in": "header"
        }
    },
    "definitions": {
        "ScaleRequest": {
            "type": "object",
            "properties": {
                "root": {
                    "type": "string",
                    "default": "C",
                    "description": "Root note (e.g., 'C', 'F#', 'Bb')",
                    "pattern": "^[A-G](#|b)?$"
                },
                "type": {
                    "type": "string",
                    "default": "major",
                    "description": "Scale type",
                    "enum": ["major", "minor", "minor_harmonic", "minor_melodic", "dorian", "phrygian", "lydian", "mixolydian", "locrian", "pentatonic_major", "pentatonic_minor", "blues_minor", "whole_tone", "chromatic", "diminished"]
                },
                "octaves": {
                    "type": "integer",
                    "default": 1,
                    "minimum": 1,
                    "maximum": 4,
                    "description": "Number of octaves"
                }
            }
        },
        "ScaleResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "scale": {
                    "type": "object",
                    "properties": {
                        "root": {"type": "string"},
                        "type": {"type": "string"},
                        "name": {"type": "string"},
                        "notes": {"type": "array", "items": {"type": "string"}},
                        "intervals": {"type": "array", "items": {"type": "string"}},
                        "degrees": {"type": "object"}
                    }
                },
                "error": {"type": "string"}
            }
        },
        "ChordRequest": {
            "type": "object",
            "properties": {
                "root": {
                    "type": "string",
                    "default": "C",
                    "description": "Root note (e.g., 'C', 'F#', 'Bb')",
                    "pattern": "^[A-G](#|b)?$"
                },
                "quality": {
                    "type": "string",
                    "default": "maj",
                    "description": "Chord quality",
                    "enum": ["maj", "min", "dim", "aug", "dom7", "maj7", "min7", "dim7", "sus2", "sus4", "dom9", "dom11", "dom13", "maj9", "min9", "min11", "min13"]
                }
            }
        },
        "ChordResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "chord": {
                    "type": "object",
                    "properties": {
                        "root": {"type": "string"},
                        "quality": {"type": "string"},
                        "name": {"type": "string"},
                        "notes": {"type": "array", "items": {"type": "string"}},
                        "intervals": {"type": "array", "items": {"type": "string"}},
                        "semitones": {"type": "array", "items": {"type": "integer"}}
                    }
                },
                "error": {"type": "string"}
            }
        },
        "ProgressionRequest": {
            "type": "object",
            "properties": {
                "chords": {
                    "type": "array",
                    "items": {"type": "string"},
                    "minItems": 1,
                    "description": "List of chord strings (e.g., ['C', 'F', 'G', 'C'])"
                }
            },
            "required": ["chords"]
        },
        "ProgressionAnalyzeRequest": {
            "type": "object",
            "properties": {
                "chords": {
                    "type": "array",
                    "items": {"type": "string"},
                    "minItems": 1,
                    "description": "List of chord strings"
                },
                "key": {
                    "type": "string",
                    "description": "Optional key for analysis (e.g., 'C', 'Am')",
                    "pattern": "^[A-G](#|b)?(m)?$"
                }
            },
            "required": ["chords"]
        },
        "ProgressionResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "progression": {
                    "type": "object",
                    "properties": {
                        "chords": {"type": "array", "items": {"type": "string"}},
                        "key": {"type": "string"}
                    }
                },
                "error": {"type": "string"}
            }
        },
        "HealthResponse": {
            "type": "object",
            "properties": {
                "status": {"type": "string"},
                "version": {"type": "string"}
            }
        },
        "ErrorResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean", "example": False},
                "error": {"type": "string"}
            }
        },
        "EarTrainingExerciseRequest": {
            "type": "object",
            "properties": {
                "type": {
                    "type": "string",
                    "default": "note_recognition",
                    "enum": ["note_recognition", "interval_recognition", "chord_quality", "chord_type", "scale_type", "chord_progression", "melodic_dictation"]
                },
                "difficulty": {
                    "type": "string",
                    "default": "beginner",
                    "enum": ["beginner", "intermediate", "advanced"]
                },
                "num_notes": {"type": "integer", "default": 1, "minimum": 1, "maximum": 5},
                "num_options": {"type": "integer", "default": 4, "minimum": 2, "maximum": 8},
                "length": {"type": "integer", "default": 4, "minimum": 2, "maximum": 8}
            }
        },
        "EarTrainingExerciseResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "question": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "type": {"type": "string"},
                        "difficulty": {"type": "string"},
                        "question_text": {"type": "string"},
                        "options": {"type": "array", "items": {"type": "string"}},
                        "audio_data": {"type": "object"}
                    }
                },
                "error": {"type": "string"}
            }
        },
        "EarTrainingSessionStartRequest": {
            "type": "object",
            "properties": {
                "difficulty": {
                    "type": "string",
                    "default": "beginner",
                    "enum": ["beginner", "intermediate", "advanced"]
                },
                "count": {"type": "integer", "default": 10, "minimum": 1, "maximum": 50},
                "types": {
                    "type": "array",
                    "items": {"type": "string", "enum": ["note_recognition", "interval_recognition", "chord_quality", "chord_type", "scale_type", "chord_progression", "melodic_dictation"]}
                }
            }
        },
        "EarTrainingSessionStartResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "session_id": {"type": "string"},
                "total_questions": {"type": "integer"},
                "current_question": {
                    "type": "object",
                    "properties": {
                        "id": {"type": "string"},
                        "type": {"type": "string"},
                        "question_text": {"type": "string"},
                        "options": {"type": "array", "items": {"type": "string"}},
                        "audio_data": {"type": "object"}
                    }
                },
                "error": {"type": "string"}
            }
        },
        "EarTrainingAnswerRequest": {
            "type": "object",
            "properties": {
                "answer": {"type": "string"}
            }
        },
        "EarTrainingAnswerResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "result": {
                    "type": "object",
                    "properties": {
                        "correct": {"type": "boolean"},
                        "score": {"type": "integer"},
                        "feedback": {"type": "string"}
                    }
                },
                "next_question": {"type": "object"},
                "progress": {
                    "type": "object",
                    "properties": {
                        "current": {"type": "integer"},
                        "total": {"type": "integer"}
                    }
                },
                "error": {"type": "string"}
            }
        },
        "EarTrainingSummaryResponse": {
            "type": "object",
            "properties": {
                "success": {"type": "boolean"},
                "summary": {
                    "type": "object",
                    "properties": {
                        "total_questions": {"type": "integer"},
                        "correct": {"type": "integer"},
                        "incorrect": {"type": "integer"},
                        "score": {"type": "integer"},
                        "max_score": {"type": "integer"},
                        "percentage": {"type": "number"}
                    }
                },
                "error": {"type": "string"}
            }
        }
    }
}


SWAGGER_CONFIG = {
    "headers": [],
    "specs": [
        {
            "endpoint": "apispec_1",
            "route": "/apispec_1.json",
            "rule_filter": lambda rule: True,
            "model_filter": lambda tag: True,
        }
    ],
    "static_url_path": "/flasgger_static",
    "swagger_ui": True,
    "specs_route": "/apidocs/",
    "swagger_ui_config": {
        "docExpansion": "list",
        "filter": True,
        "showExtensions": True,
        "showCommonExtensions": True
    }
}


def init_swagger(app):
    """Initialize Swagger documentation for the Flask app."""
    return Swagger(app, template=SWAGGER_TEMPLATE, config=SWAGGER_CONFIG)
