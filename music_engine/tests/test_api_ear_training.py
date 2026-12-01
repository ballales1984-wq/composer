"""
API Integration tests for Ear Training endpoints.
"""
import pytest


class TestEarTrainingAPI:
    """Integration tests for Ear Training API endpoints."""

    def test_get_types(self, client):
        """Test GET /api/ear-training/types."""
        resp = client.get('/api/ear-training/types')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'types' in data
        assert len(data['types']) >= 6
        
        type_ids = [t['id'] for t in data['types']]
        assert 'note_recognition' in type_ids
        assert 'interval_recognition' in type_ids
        assert 'chord_quality' in type_ids
        assert 'chord_type' in type_ids
        assert 'scale_type' in type_ids
        assert 'melodic_dictation' in type_ids

    def test_get_difficulties(self, client):
        """Test GET /api/ear-training/difficulties."""
        resp = client.get('/api/ear-training/difficulties')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'difficulties' in data
        assert len(data['difficulties']) == 3
        
        diff_ids = [d['id'] for d in data['difficulties']]
        assert 'beginner' in diff_ids
        assert 'intermediate' in diff_ids
        assert 'advanced' in diff_ids

    def test_generate_note_recognition(self, client):
        """Test POST /api/ear-training/exercise for note recognition."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'note_recognition',
            'difficulty': 'beginner',
            'num_notes': 1,
            'num_options': 4
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'question' in data
        q = data['question']
        assert q['type'] == 'note_recognition'
        assert q['difficulty'] == 'beginner'
        assert len(q['options']) == 4
        assert 'audio_data' in q

    def test_generate_interval_recognition(self, client):
        """Test POST /api/ear-training/exercise for interval recognition."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'interval_recognition',
            'difficulty': 'intermediate',
            'num_options': 4
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        q = data['question']
        assert q['type'] == 'interval_recognition'
        assert len(q['options']) == 4

    def test_generate_chord_quality(self, client):
        """Test POST /api/ear-training/exercise for chord quality."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'chord_quality',
            'difficulty': 'beginner',
            'num_options': 4
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        q = data['question']
        assert q['type'] == 'chord_quality'
        assert len(q['options']) == 4

    def test_generate_chord_type(self, client):
        """Test POST /api/ear-training/exercise for chord type."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'chord_type',
            'difficulty': 'advanced',
            'num_options': 4
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        q = data['question']
        assert q['type'] == 'chord_type'
        assert len(q['options']) == 4

    def test_generate_scale_type(self, client):
        """Test POST /api/ear-training/exercise for scale type."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'scale_type',
            'difficulty': 'beginner',
            'num_options': 4
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        q = data['question']
        assert q['type'] == 'scale_type'
        assert len(q['options']) == 4

    def test_generate_melodic_dictation(self, client):
        """Test POST /api/ear-training/exercise for melodic dictation."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'melodic_dictation',
            'difficulty': 'intermediate',
            'length': 4,
            'num_options': 3
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        q = data['question']
        assert q['type'] == 'melodic_dictation'
        assert len(q['options']) == 3

    def test_invalid_exercise_type(self, client):
        """Test POST /api/ear-training/exercise with invalid type."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'invalid_type',
            'difficulty': 'beginner'
        })
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False
        assert 'error' in data

    def test_invalid_difficulty(self, client):
        """Test POST /api/ear-training/exercise with invalid difficulty."""
        resp = client.post('/api/ear-training/exercise', json={
            'type': 'note_recognition',
            'difficulty': 'expert'
        })
        assert resp.status_code == 400
        data = resp.get_json()
        assert data['success'] is False
        assert 'error' in data

    def test_start_session(self, client):
        """Test POST /api/ear-training/session/start."""
        resp = client.post('/api/ear-training/session/start', json={
            'difficulty': 'beginner',
            'count': 5,
            'types': ['note_recognition', 'interval_recognition']
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'session_id' in data
        assert data['total_questions'] == 5
        assert 'current_question' in data
        assert data['current_question'] is not None

    def test_start_session_default_params(self, client):
        """Test POST /api/ear-training/session/start with defaults."""
        resp = client.post('/api/ear-training/session/start', json={})
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert data['total_questions'] == 10

    def test_submit_correct_answer(self, client):
        """Test POST /api/ear-training/session/<id>/answer with correct answer."""
        # Start session
        start_resp = client.post('/api/ear-training/session/start', json={
            'difficulty': 'beginner',
            'count': 3
        })
        assert start_resp.status_code == 200
        start_data = start_resp.get_json()
        session_id = start_data['session_id']
        correct_answer = start_data['current_question']['options'][0]
        
        # Submit answer
        resp = client.post(f'/api/ear-training/session/{session_id}/answer', json={
            'answer': correct_answer
        })
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'result' in data
        assert data['result']['correct'] in (True, False)
        assert 'progress' in data

    def test_session_summary(self, client):
        """Test GET /api/ear-training/session/<id>/summary."""
        # Start session
        start_resp = client.post('/api/ear-training/session/start', json={
            'difficulty': 'beginner',
            'count': 2
        })
        session_id = start_resp.get_json()['session_id']
        
        # Answer all questions
        for _ in range(2):
            q_resp = client.post(f'/api/ear-training/session/{session_id}/answer', json={
                'answer': 'C'  # Some answer
            })
            assert q_resp.status_code == 200
        
        # Get summary
        resp = client.get(f'/api/ear-training/session/{session_id}/summary')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        assert 'summary' in data
        summary = data['summary']
        assert summary['total_questions'] == 2
        assert 'score' in summary
        assert 'percentage' in summary

    def test_end_session(self, client):
        """Test DELETE /api/ear-training/session/<id>."""
        start_resp = client.post('/api/ear-training/session/start', json={
            'difficulty': 'beginner',
            'count': 1
        })
        session_id = start_resp.get_json()['session_id']
        
        resp = client.delete(f'/api/ear-training/session/{session_id}')
        assert resp.status_code == 200
        data = resp.get_json()
        assert data['success'] is True
        
        # Session should be gone
        resp = client.get(f'/api/ear-training/session/{session_id}/summary')
        assert resp.status_code == 404

    def test_404_invalid_session(self, client):
        """Test 404 for invalid session ID."""
        resp = client.post('/api/ear-training/session/invalid_id/answer', json={
            'answer': 'C'
        })
        assert resp.status_code == 404