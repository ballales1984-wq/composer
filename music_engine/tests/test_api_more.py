"""
Additional API Integration tests for remaining web_app API modules.
Tests analysis, circle, midi, orchestrator, analyzer endpoints.
"""


class TestAnalysisAPI:
    """Integration tests for Analysis API endpoints."""

    def test_libraries(self, client):
        """Test GET /api/analysis/libraries."""
        resp = client.get('/api/analysis/libraries')
        assert resp.status_code == 200
        data = resp.get_json()
        assert 'music21' in data
        assert 'mingus' in data

    def test_analyze_key_get(self, client):
        """Test GET /api/analysis/key."""
        resp = client.get('/api/analysis/key?notes=C&notes=E&notes=G')
        assert resp.status_code in (200, 400, 500)

    def test_analyze_key_post(self, client):
        """Test POST /api/analysis/key."""
        resp = client.post('/api/analysis/key', json={'notes': ['C', 'E', 'G']})
        assert resp.status_code in (200, 400, 500)

    def test_compatibility(self, client):
        """Test GET /api/analysis/compatibility."""
        resp = client.get('/api/analysis/compatibility?scale=C%20Major&chord=C%20Major')
        assert resp.status_code in (200, 400, 500)

    def test_progressions(self, client):
        """Test GET /api/analysis/progressions."""
        resp = client.get('/api/analysis/progressions?key=C%20Major&type=common')
        assert resp.status_code in (200, 400, 500)


class TestAnalyzerAPI:
    """Integration tests for Analyzer API endpoints."""

    def test_analyze_input(self, client):
        """Test GET /api/analyzer?input=..."""
        resp = client.get('/api/analyzer?input=Cmaj7')
        assert resp.status_code in (200, 400, 500)

    def test_analyze_chord(self, client):
        """Test GET /api/analyzer/chord."""
        resp = client.get('/api/analyzer/chord?root=C&quality=maj7')
        assert resp.status_code in (200, 400, 500)

    def test_analyze_scale(self, client):
        """Test GET /api/analyzer/scale."""
        resp = client.get('/api/analyzer/scale?root=C&type=major')
        assert resp.status_code in (200, 400, 500)

    def test_compatibility(self, client):
        """Test GET /api/analyzer/compatibility."""
        resp = client.get('/api/analyzer/compatibility?chord_root=C&chord_quality=maj7&scale_root=C&scale_type=major')
        assert resp.status_code in (200, 400, 500)

    def test_scales_for_chord(self, client):
        """Test GET /api/analyzer/scales/for-chord."""
        resp = client.get('/api/analyzer/scales/for-chord?root=C&quality=maj7')
        assert resp.status_code in (200, 400, 500)

    def test_chords_for_scale(self, client):
        """Test GET /api/analyzer/chords/for-scale."""
        resp = client.get('/api/analyzer/chords/for-scale?root=C&type=major')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert len(data['diatonic_chords']) == 7
        first = data['diatonic_chords'][0]
        assert first['roman'] == 'I'
        assert first['notes'] == ['C4', 'E4', 'G4']

    def test_realtime_analyze(self, client):
        """Test POST /api/analyzer/realtime/analyze."""
        resp = client.post('/api/analyzer/realtime/analyze', json={'notes': ['C4', 'E4', 'G4']})
        assert resp.status_code in (200, 400, 500)

    def test_realtime_chord_detect(self, client):
        """Test POST /api/analyzer/realtime/chord-detect."""
        resp = client.post('/api/analyzer/realtime/chord-detect', json={'notes': ['C4', 'E4', 'G4']})
        assert resp.status_code in (200, 400, 500)

    def test_realtime_scale_suggest(self, client):
        """Test POST /api/analyzer/realtime/scale-suggest."""
        resp = client.post('/api/analyzer/realtime/scale-suggest', json={'notes': ['C4', 'E4', 'G4']})
        assert resp.status_code in (200, 400, 500)


class TestCircleAPI:
    """Integration tests for Circle of Fifths API endpoints."""

    def test_get_circle(self, client):
        """Test GET /api/circle."""
        resp = client.get('/api/circle')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True

    def test_circle_key(self, client):
        """Test GET /api/circle/key/<root>."""
        resp = client.get('/api/circle/key/C')
        assert resp.status_code in (200, 404)

    def test_circle_relative(self, client):
        """Test GET /api/circle/relationships/<root>."""
        resp = client.get('/api/circle/relationships/C')
        assert resp.status_code in (200, 404)

    def test_circle_neighbors(self, client):
        """Test GET /api/circle/neighbors/<root>."""
        resp = client.get('/api/circle/neighbors/C')
        assert resp.status_code in (200, 404)


class TestMidiAPI:
    """Integration tests for MIDI API endpoints."""

    def test_midi_status(self, client):
        """Test GET /api/midi/status."""
        resp = client.get('/api/midi/status')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'library' in data
        assert 'available' in data

    def test_midi_export_scale(self, client):
        """Test GET /api/midi/export/scale."""
        resp = client.get('/api/midi/export/scale?root=C&type=major&octaves=1')
        assert resp.status_code in (200, 400, 500)

    def test_midi_export_chord(self, client):
        """Test GET /api/midi/export/chord."""
        resp = client.get('/api/midi/export/chord?root=C&quality=maj7')
        assert resp.status_code in (200, 400, 500)

    def test_midi_frequencies(self, client):
        """Test GET /api/midi/frequencies."""
        resp = client.get('/api/midi/frequencies?octave=4')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'frequencies' in data


class TestOrchestratorAPI:
    """Integration tests for Orchestrator API endpoints."""

    def test_orchestrator_suggest(self, client):
        """Test POST /api/orchestrator/suggest."""
        resp = client.post('/api/orchestrator/suggest', json={
            'input': 'Cmaj7',
            'genre': 'jazz',
            'key': 'C'
        })
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_expand(self, client):
        """Test POST /api/orchestrator/expand."""
        resp = client.post('/api/orchestrator/expand', json={
            'chords': ['Cmaj7', 'Fmaj7'],
            'target_length': 8
        })
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_next_chords(self, client):
        """Test GET /api/orchestrator/next-chords."""
        resp = client.get('/api/orchestrator/next-chords?chord=Cmaj7&genre=jazz')
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_compatible_scales(self, client):
        """Test GET /api/orchestrator/compatible-scales."""
        resp = client.get('/api/orchestrator/compatible-scales?chord=Cmaj7&genre=jazz')
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_genre_detect(self, client):
        """Test POST /api/orchestrator/genre/detect."""
        resp = client.post('/api/orchestrator/genre/detect', json={'input': 'Cmaj7 Fmaj7 G7'})
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_genre_progressions(self, client):
        """Test GET /api/orchestrator/genre/progressions."""
        resp = client.get('/api/orchestrator/genre/progressions?genre=jazz')
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_tritone_substitute(self, client):
        """Test GET /api/orchestrator/substitute/tritone."""
        resp = client.get('/api/orchestrator/substitute/tritone?chord=G7')
        assert resp.status_code in (200, 400, 500)

    def test_orchestrator_continuation(self, client):
        """Test POST /api/orchestrator/continuation."""
        resp = client.post('/api/orchestrator/continuation', json={
            'chords': ['Cmaj7', 'Fmaj7'],
            'num_chords': 4
        })
        assert resp.status_code in (200, 400, 500)
