"""
API Integration tests for the Music Theory Engine web API.
Tests all API endpoints with proper validation.
"""

import pytest


class TestScalesAPI:
    """Integration tests for Scales API endpoints."""

    def test_get_scale_basic(self, client):
        """Test GET /api/scales with default parameters."""
        resp = client.get('/api/scales')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'scale' in data
        assert data['scale']['root'] == 'C4'
        assert data['scale']['type'] == 'major'

    def test_get_scale_custom(self, client):
        """Test GET /api/scales with custom parameters."""
        resp = client.get('/api/scales?root=F&type=minor&octaves=2')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['scale']['root'] == 'F4'
        assert data['scale']['type'] == 'minor'
        # Scale returns 7 notes (one octave by default)
        assert len(data['scale']['notes']) >= 7

    def test_get_scale_invalid_root(self, client):
        """Test GET /api/scales with invalid root note."""
        resp = client.get('/api/scales?root=H')
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False
        assert 'error' in data

    def test_get_scale_invalid_octaves(self, client):
        """Test GET /api/scales with invalid octaves."""
        resp = client.get('/api/scales?octaves=10')
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False

    def test_list_scale_types(self, client):
        """Test GET /api/scales/list."""
        resp = client.get('/api/scales/list')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'scale_types' in data
        assert len(data['scale_types']) >= 15
        scale_ids = [s['id'] for s in data['scale_types']]
        assert 'major' in scale_ids
        assert 'dorian' in scale_ids

    def test_transpose_scale(self, client):
        """Test POST /api/scales/transpose."""
        resp = client.post('/api/scales/transpose', json={
            'root': 'C',
            'type': 'major',
            'semitones': 2
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['original']['root'] == 'C4'
        assert data['transposed']['root'] == 'D4'

    def test_scale_chords(self, client):
        """Test GET /api/scales/chords."""
        resp = client.get('/api/scales/chords?root=C&type=major')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'chords' in data
        assert len(data['chords']) == 7


class TestChordsAPI:
    """Integration tests for Chords API endpoints."""

    def test_get_chord_basic(self, client):
        """Test GET /api/chords with default parameters."""
        resp = client.get('/api/chords')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['chord']['root'] == 'C4'
        assert data['chord']['quality'] == 'maj'

    def test_get_chord_custom(self, client):
        """Test GET /api/chords with custom parameters."""
        resp = client.get('/api/chords?root=F&quality=min7')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['chord']['root'] == 'F4'
        assert data['chord']['quality'] == 'min7'

    def test_list_chord_qualities(self, client):
        """Test GET /api/chords/list."""
        resp = client.get('/api/chords/list')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'qualities' in data
        assert len(data['qualities']) >= 20

    def test_chord_inversions(self, client):
        """Test GET /api/chords/inversions."""
        resp = client.get('/api/chords/inversions?root=C&quality=maj')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'inversions' in data
        assert len(data['inversions']) == 3  # Root, 1st, 2nd

    def test_chord_voicing(self, client):
        """Test GET /api/chords/voicing."""
        resp = client.get('/api/chords/voicing?root=C&quality=maj&octave=4')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'voicing' in data

    def test_chord_positions_realistic(self, client):
        """Test GET /api/chords/positions with realistic mode."""
        resp = client.get('/api/chords/positions?root=C&quality=maj&mode=realistic')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['mode'] == 'realistic'
        assert 'voicings' in data
        assert 'note_positions' in data

    def test_chord_positions_theoretical(self, client):
        """Test GET /api/chords/positions with theoretical mode."""
        resp = client.get('/api/chords/positions?root=C&quality=maj&mode=theoretical')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['mode'] == 'theoretical'

    def test_chord_invalid_root(self, client):
        """Test GET /api/chords with invalid root."""
        resp = client.get('/api/chords?root=H')
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False


class TestProgressionsAPI:
    """Integration tests for Progressions API endpoints."""

    def test_list_progressions(self, client):
        """Test GET /api/progressions/list."""
        resp = client.get('/api/progressions/list')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'progressions' in data

    def test_create_progression(self, client):
        """Test POST /api/progressions."""
        resp = client.post('/api/progressions', json={
            'chords': ['C', 'F', 'G', 'C']
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'progression' in data

    def test_analyze_progression(self, client):
        """Test GET /api/progressions/analyze."""
        resp = client.get('/api/progressions/analyze?chords=C&chords=F&chords=G&chords=C')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'analysis' in data
        assert 'key' in data['analysis']
        assert 'chords' in data['analysis']

    def test_roman_numerals(self, client):
        """Test GET /api/progressions/roman."""
        resp = client.get('/api/progressions/roman?key=C&chords=C&chords=F&chords=G&chords=C')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'roman_numerals' in data
        assert data['roman_numerals'][0] == 'I'

    def test_invalid_progression(self, client):
        """Test analyzing invalid progression."""
        resp = client.get('/api/progressions/analyze')
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False


class TestHealthAndRoot:
    """Tests for health check and root endpoints."""

    def test_health_check(self, client):
        """Test GET /health."""
        resp = client.get('/health')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['status'] == 'ok'

    def test_root_page(self, client):
        """Test GET / returns HTML."""
        resp = client.get('/')
        assert resp.status_code == 200
        assert 'text/html' in resp.content_type

    def test_swagger_ui(self, client):
        """Test Swagger UI is accessible."""
        resp = client.get('/apidocs/')
        assert resp.status_code == 200
        assert 'text/html' in resp.content_type

    def test_swagger_spec(self, client):
        """Test Swagger JSON spec."""
        resp = client.get('/apispec_1.json')
        assert resp.status_code == 200
        data = resp.get_json()
        assert 'swagger' in data
        assert 'paths' in data


class TestErrorHandling:
    """Tests for error handling across API."""

    def test_404_endpoint(self, client):
        """Test 404 for non-existent endpoint."""
        resp = client.get('/api/nonexistent')
        assert resp.status_code == 404

    def test_invalid_json(self, client):
        """Test POST with invalid JSON."""
        resp = client.post('/api/scales/transpose', data='invalid json')
        assert resp.status_code in (400, 415)

    def test_missing_required_params(self, client):
        """Test missing required parameters."""
        resp = client.post('/api/progressions', json={})
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False


# Fixtures
@pytest.fixture
def client():
    """Create a test client for the Flask app."""
    import sys
    sys.path.insert(0, r'C:\Users\user\composer')
    from web_app.app import app
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client
