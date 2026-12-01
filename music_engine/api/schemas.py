"""
Pydantic models for API request/response validation.
"""
import re
from typing import Any, Dict, List, Optional

from pydantic import BaseModel, ConfigDict, Field, field_validator

# --- Note/Root validation ---
NOTE_PATTERN = r'^[A-G](#|b)?$'
ROOT_PATTERN = r'^[A-G](#|b)?$'


def validate_note_name(v: str) -> str:
    """Validate note name format (e.g., 'C4', 'F#3')."""
    if not re.match(r'^[A-G](#|b)?\d+$', v):
        raise ValueError(f"Invalid note format: {v}. Expected format like 'C4' or 'F#3'")
    return v


def validate_root(v: str) -> str:
    """Validate root note format (e.g., 'C', 'F#', 'Bb')."""
    if not re.match(ROOT_PATTERN, v):
        raise ValueError(f"Invalid root note: {v}. Expected format like 'C', 'F#', or 'Bb'")
    return v.upper()


# --- Scale Models ---
class ScaleRequest(BaseModel):
    """Request model for scale operations."""
    root: str = Field(default='C', description="Root note (e.g., 'C', 'F#', 'Bb')")
    type: str = Field(default='major', description="Scale type (e.g., 'major', 'minor', 'dorian')")
    octaves: int = Field(default=1, ge=1, le=4, description="Number of octaves")

    @field_validator('root')
    @classmethod
    def validate_root_field(cls, v):
        return validate_root(v)


class ScaleTransposeRequest(BaseModel):
    """Request model for scale transposition."""
    root: str = Field(default='C', description="Root note")
    type: str = Field(default='major', description="Scale type")
    semitones: int = Field(default=0, ge=-24, le=24, description="Semitones to transpose")

    @field_validator('root')
    @classmethod
    def validate_root_field(cls, v):
        return validate_root(v)


class ScaleResponse(BaseModel):
    """Response model for scale data."""
    model_config = ConfigDict(from_attributes=True)

    success: bool = True
    scale: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class ScaleListResponse(BaseModel):
    """Response model for scale types list."""
    success: bool = True
    scale_types: List[Dict[str, Any]] = []
    error: Optional[str] = None


# --- Chord Models ---
class ChordRequest(BaseModel):
    """Request model for chord operations."""
    root: str = Field(default='C', description="Root note (e.g., 'C', 'F#', 'Bb')")
    quality: str = Field(default='maj', description="Chord quality (e.g., 'maj', 'min', 'dom7', 'maj7')")

    @field_validator('root')
    @classmethod
    def validate_root_field(cls, v):
        return validate_root(v)


class ChordInversionsRequest(BaseModel):
    """Request model for chord inversions."""
    root: str = Field(default='C', description="Root note")
    quality: str = Field(default='maj', description="Chord quality")

    @field_validator('root')
    @classmethod
    def validate_root_field(cls, v):
        return validate_root(v)


class ChordVoicingRequest(BaseModel):
    """Request model for chord voicing."""
    root: str = Field(default='C', description="Root note")
    quality: str = Field(default='maj', description="Chord quality")
    octave: int = Field(default=4, ge=0, le=8, description="Starting octave")

    @field_validator('root')
    @classmethod
    def validate_root_field(cls, v):
        return validate_root(v)


class ChordPlayRequest(BaseModel):
    """Request model for playing a chord."""
    notes: List[str] = Field(..., min_length=1, description="List of note names to play")
    duration: float = Field(default=2.0, gt=0, le=10, description="Duration in seconds")

    @field_validator('notes')
    @classmethod
    def validate_notes(cls, v):
        for note in v:
            validate_note_name(note)
        return v


class ChordPositionsRequest(BaseModel):
    """Request model for chord positions on fretboard."""
    root: str = Field(default='C', description="Root note")
    quality: str = Field(default='maj', description="Chord quality")
    max_fret: int = Field(default=12, ge=1, le=24, description="Maximum fret number")
    mode: str = Field(default='realistic', pattern='^(realistic|theoretical)$', description="Voicing mode")

    @field_validator('root')
    @classmethod
    def validate_root_field(cls, v):
        return validate_root(v)


class ChordResponse(BaseModel):
    """Response model for chord data."""
    success: bool = True
    chord: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class ChordListResponse(BaseModel):
    """Response model for chord qualities list."""
    success: bool = True
    qualities: List[Dict[str, Any]] = []
    error: Optional[str] = None


# --- Progression Models ---
class ProgressionRequest(BaseModel):
    """Request model for creating a progression."""
    chords: List[str] = Field(..., min_length=1, description="List of chord strings (e.g., ['C', 'F', 'G', 'C'])")


class ProgressionAnalyzeRequest(BaseModel):
    """Request model for analyzing a progression."""
    chords: List[str] = Field(..., min_length=1, description="List of chord strings")
    key: Optional[str] = Field(default=None, description="Optional key for analysis (e.g., 'C', 'Am')")


class ProgressionRomanRequest(BaseModel):
    """Request model for Roman numeral conversion."""
    key: str = Field(default='C', description="Key for Roman numeral analysis")
    chords: List[str] = Field(..., min_length=1, description="List of chord strings")

    @field_validator('key')
    @classmethod
    def validate_key(cls, v):
        return validate_root(v)


class ProgressionResponse(BaseModel):
    """Response model for progression data."""
    success: bool = True
    progression: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class ProgressionAnalyzeResponse(BaseModel):
    """Response model for progression analysis."""
    success: bool = True
    analysis: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class ProgressionRomanResponse(BaseModel):
    """Response model for Roman numeral conversion."""
    success: bool = True
    key: str = 'C'
    chords: List[str] = []
    roman_numerals: List[str] = []
    error: Optional[str] = None


# --- Circle of Fifths Models ---
class CircleRequest(BaseModel):
    """Request model for circle of fifths operations."""
    key: str = Field(default='C', description="Key for circle operations")

    @field_validator('key')
    @classmethod
    def validate_key(cls, v):
        return validate_root(v)


class CircleResponse(BaseModel):
    """Response model for circle of fifths data."""
    success: bool = True
    circle: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


# --- MIDI Models ---
class MidiRequest(BaseModel):
    """Request model for MIDI operations."""
    notes: List[str] = Field(..., min_length=1, description="List of note names")
    duration: float = Field(default=1.0, gt=0, le=10, description="Note duration")
    velocity: int = Field(default=100, ge=1, le=127, description="MIDI velocity")
    tempo: int = Field(default=120, ge=30, le=300, description="Tempo in BPM")

    @field_validator('notes')
    @classmethod
    def validate_notes(cls, v):
        for note in v:
            validate_note_name(note)
        return v


class MidiResponse(BaseModel):
    """Response model for MIDI operations."""
    success: bool = True
    midi_data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


# --- Analysis Models ---
class AnalysisRequest(BaseModel):
    """Request model for analysis operations."""
    text: Optional[str] = Field(default=None, description="Text to analyze")
    notes: Optional[List[str]] = Field(default=None, description="Notes to analyze")
    chords: Optional[List[str]] = Field(default=None, description="Chords to analyze")

    @field_validator('notes')
    @classmethod
    def validate_notes(cls, v):
        if v:
            for note in v:
                validate_note_name(note)
        return v


class AnalysisResponse(BaseModel):
    """Response model for analysis operations."""
    success: bool = True
    analysis: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


# --- Orchestrator Models ---
class OrchestratorGenerateRequest(BaseModel):
    """Request model for orchestrator generation."""
    style: str = Field(default='pop', description="Musical style/genre")
    key: str = Field(default='C', description="Key for generation")
    length: int = Field(default=4, ge=1, le=32, description="Number of measures")
    tempo: int = Field(default=120, ge=60, le=200, description="Tempo in BPM")
    complexity: str = Field(default='medium', pattern='^(simple|medium|complex)$', description="Complexity level")

    @field_validator('key')
    @classmethod
    def validate_key(cls, v):
        return validate_root(v)


class OrchestratorResponse(BaseModel):
    """Response model for orchestrator operations."""
    success: bool = True
    result: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


# --- Health Check Model ---
class HealthResponse(BaseModel):
    """Response model for health check."""
    status: str = 'ok'
    version: str = '1.0.0'


# --- Ear Training Models ---
class EarTrainingExerciseRequest(BaseModel):
    """Request model for generating an ear training exercise."""
    type: str = Field(default='note_recognition', description="Exercise type")
    difficulty: str = Field(default='beginner', description="Difficulty level")
    num_notes: int = Field(default=1, ge=1, le=5, description="Number of notes for note recognition")
    num_options: int = Field(default=4, ge=2, le=8, description="Number of answer options")
    length: int = Field(default=4, ge=2, le=8, description="Melody length for dictation")


class EarTrainingExerciseResponse(BaseModel):
    """Response model for ear training exercise."""
    success: bool = True
    question: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class EarTrainingSessionStartRequest(BaseModel):
    """Request model for starting an ear training session."""
    difficulty: str = Field(default='beginner', description="Difficulty level")
    count: int = Field(default=10, ge=1, le=50, description="Number of questions")
    types: Optional[List[str]] = Field(default=None, description="List of exercise types")


class EarTrainingSessionStartResponse(BaseModel):
    """Response model for starting an ear training session."""
    success: bool = True
    session_id: Optional[str] = None
    total_questions: Optional[int] = None
    current_question: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class EarTrainingAnswerRequest(BaseModel):
    """Request model for submitting an answer."""
    answer: str = Field(default='', description="User's answer")


class EarTrainingAnswerResponse(BaseModel):
    """Response model for answer submission."""
    success: bool = True
    result: Optional[Dict[str, Any]] = None
    next_question: Optional[Dict[str, Any]] = None
    progress: Optional[Dict[str, int]] = None
    error: Optional[str] = None


class EarTrainingSummaryResponse(BaseModel):
    """Response model for session summary."""
    success: bool = True
    summary: Optional[Dict[str, Any]] = None
    error: Optional[str] = None


class EarTrainingTypesResponse(BaseModel):
    """Response model for exercise types."""
    success: bool = True
    types: List[Dict[str, str]] = []


class EarTrainingDifficultiesResponse(BaseModel):
    """Response model for difficulty levels."""
    success: bool = True
    difficulties: List[Dict[str, str]] = []
