import io
from fastapi.testclient import TestClient
from PIL import Image
from backend.main import app
client=TestClient(app)
def png():
    stream=io.BytesIO(); Image.new('RGB',(20,20),'white').save(stream,'PNG'); return stream.getvalue()
def test_health(): assert client.get('/api/health').status_code==200
def test_invalid_type(): assert client.post('/api/analyze',files={'file':('bad.txt',b'x','text/plain')}).status_code==415
def test_analysis(monkeypatch):
    monkeypatch.setattr('backend.main.languages',lambda:['eng'])
    monkeypatch.setattr('backend.main.pytesseract.image_to_string',lambda *_args,**_kwargs:'Tab. Paracetamol 500 mg\n1-0-1\n5 days')
    response=client.post('/api/analyze',files={'file':('demo.png',png(),'image/png')})
    assert response.status_code==200 and response.json()['medicines'][0]['medicine']=='Paracetamol'
