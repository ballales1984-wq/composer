const ROOT_NOTES = ['C', 'C#', 'D', 'D#', 'E', 'F', 'F#', 'G', 'G#', 'A', 'A#', 'B'];
const OCTAVE = 4;

const DEGREE_FAMILY_COLORS = {
    tonic: '#10b981',
    subdominant: '#3b82f6',
    dominant: '#ef4444',
    other: '#a855f7',
};

function familyForDegree(degree) {
    if (degree === 1 || degree === 6 || degree === 3) return 'tonic';
    if (degree === 2 || degree === 4) return 'subdominant';
    if (degree === 5 || degree === 7) return 'dominant';
    return 'other';
}

function stripOctave(note) {
    return String(note).replace(/\d+$/, '');
}

function relativeSemitones(semitones) {
    const s = semitones || [];
    if (!s.length) return [];
    const base = s[0];
    return s.map(v => v - base);
}

function prettyChordName(name) {
    return String(name).replace(/(Major|Minor|Diminished|Augmented|Dominant|Suspended)/, ' $1');
}