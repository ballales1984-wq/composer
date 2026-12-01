"""Integration tests for the web API endpoints."""

import pytest


class TestPages:
    """Every public page must render."""

    @pytest.mark.parametrize('path', [
        '/', '/scales', '/chords', '/progressions', '/fretboard',
        '/controller', '/controller2', '/analyzer', '/learn',
        '/ear-training', '/about', '/privacy', '/terms',
    ])
    def test_page_renders(self, client, path):
        resp = client.get(path)
        assert resp.status_code == 200

    def test_favicon(self, client):
        resp = client.get('/static/favicon.svg')
        assert resp.status_code == 200
        assert 'image/svg' in resp.headers['Content-Type']


class TestChordsAPI:
    """Chords endpoints."""

    def test_get_chord(self, client):
        resp = client.get('/api/chords?root=C&quality=maj7')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['chord']['notes'] == ['C4', 'E4', 'G4', 'B4']
        assert data['chord']['semitones'] == [60, 64, 67, 71]

    def test_get_chord_invalid_quality(self, client):
        resp = client.get('/api/chords?root=C&quality=nope')
        assert resp.status_code == 400
        assert resp.get_json()['success'] is False

    def test_list_qualities(self, client):
        resp = client.get('/api/chords/list')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True

    def test_inversions(self, client):
        resp = client.get('/api/chords/inversions?root=C&quality=maj')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True

    def test_voicing(self, client):
        resp = client.get('/api/chords/voicing?root=C&quality=maj')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True

    def test_positions(self, client):
        resp = client.get('/api/chords/positions?root=C&quality=maj&max_fret=12')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True


class TestScalesAPI:
    """Scales endpoints."""

    def test_get_scale(self, client):
        resp = client.get('/api/scales?root=C&type=major')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['scale']['notes'][:3] == ['C4', 'D4', 'E4']

    def test_scale_chords_are_diatonic(self, client):
        resp = client.get('/api/scales/chords?root=C&type=major')
        assert resp.status_code == 200
        chords = resp.get_json()['chords']
        assert [c['degree'] for c in chords] == list(range(1, 8))
        assert [c['quality'] for c in chords] == [
            'maj', 'min', 'min', 'maj', 'maj', 'min', 'dim'
        ]

    def test_minor_scale_chords_are_diatonic(self, client):
        resp = client.get('/api/scales/chords?root=A&type=minor')
        assert resp.status_code == 200
        chords = resp.get_json()['chords']
        assert [c['quality'] for c in chords] == [
            'min', 'dim', 'maj', 'min', 'min', 'maj', 'maj'
        ]

    def test_list_scales(self, client):
        resp = client.get('/api/scales/list')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True


class TestProgressionsAPI:
    """Progressions endpoints."""

    def test_list(self, client):
        resp = client.get('/api/progressions/list')
        assert resp.status_code == 200
        assert len(resp.get_json()['progressions']) >= 3

    def test_analyze(self, client):
        resp = client.get('/api/progressions/analyze?chords=C&chords=F&chords=G&key=C')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True


class TestCircleAPI:
    """Circle of fifths endpoints."""

    def test_circle(self, client):
        resp = client.get('/api/circle')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True

    def test_key_info(self, client):
        resp = client.get('/api/circle/key/C')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True


class TestOrchestratorAPI:
    """Orchestrator endpoints."""

    def test_next_chords(self, client):
        resp = client.get('/api/orchestrator/next-chords?chord=Cmaj7')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True

    def test_compatible_scales(self, client):
        resp = client.get('/api/orchestrator/compatible-scales?chord=Cmaj7')
        assert resp.status_code == 200
        assert resp.get_json()['success'] is True


class TestEarTrainingAPI:
    """Ear training endpoints."""

    def test_types(self, client):
        resp = client.get('/api/ear-training/types')
        assert resp.status_code == 200

    def test_difficulties(self, client):
        resp = client.get('/api/ear-training/difficulties')
        assert resp.status_code == 200

    @pytest.mark.parametrize('difficulty', ['beginner', 'intermediate', 'advanced'])
    def test_chord_type_exercise_is_generated(self, client, difficulty):
        for _ in range(5):
            resp = client.post('/api/ear-training/exercise', json={
                'type': 'chord_type',
                'difficulty': difficulty,
                'num_options': 4,
            })
            assert resp.status_code == 200
            question = resp.get_json()['question']
            assert question['type'] == 'chord_type'
            assert len(question['options']) == 4
            assert len(set(question['options'])) == 4
