import os, tempfile, unittest, json
from unittest.mock import patch, Mock
from pathlib import Path
from fastapi.testclient import TestClient
TEMP=tempfile.TemporaryDirectory(); os.environ['MEMORYSONG_DATA']=TEMP.name
import app
client=TestClient(app.app)
S={'title':'테스트 곡','lyrics':'[Verse]\n테스트','caption':'Korean ballad','voice':'남성','duration':30}
class Tests(unittest.TestCase):
    def test_home(self):
        r=client.get('/'); self.assertEqual(r.status_code,200); self.assertIn('MemorySong AI',r.text)
    @patch('app.requests.post',side_effect=ConnectionError('offline'))
    def test_draft(self,m):
        r=client.post('/api/draft',json={'person':'친구','name':'테스트','occasion':'감사','story':'함께한 추억','genre':'발라드','mood':'감동적인','voice':'남성','duration':30}); self.assertEqual(r.status_code,200); self.assertIn('템플릿',r.json()['mode']); self.assertIn('함께한 추억',r.json()['lyrics'])
    @patch('app.ace',side_effect=ConnectionError('offline'))
    def test_offline(self,m):
        self.assertEqual(client.post('/api/generate',json=S).status_code,503)
    def test_invalid(self):
        self.assertEqual(client.post('/api/generate',json={**S,'duration':999}).status_code,422)
    @patch('app.ace')
    @patch('app.requests.get')
    def test_mock_engine_workflow(self,download,ace):
        ace.side_effect=[{'task_id':'fake-id'},[{'status':0}],[{'status':1,'result':json.dumps([{'file':'/v1/audio?path=fake'}])}]]
        fake=Mock(); fake.headers={'content-type':'audio/mpeg'}; fake.iter_content.return_value=[b'ID3'+b'0'*200]; download.return_value.__enter__.return_value=fake
        r=client.post('/api/generate',json=S); self.assertEqual(r.status_code,200); id=r.json()['id']; self.assertEqual(r.json()['status'],'processing')
        self.assertEqual(client.get('/api/songs/'+id).json()['status'],'processing')
        self.assertEqual(client.get('/api/songs/'+id).json()['status'],'complete')
        self.assertEqual(client.get('/api/audio/'+id).status_code,200)
        self.assertTrue(any(x['id']==id for x in client.get('/api/songs').json()))
    @patch('app.ace')
    def test_failed(self,ace):
        ace.side_effect=[{'task_id':'fail'},[{'status':2,'result':'failed'}]]
        id=client.post('/api/generate',json=S).json()['id']; self.assertEqual(client.get('/api/songs/'+id).json()['status'],'failed'); self.assertEqual(client.get('/api/audio/'+id).status_code,404)
if __name__=='__main__': unittest.main()
