from fastapi.testclient import TestClient
from app.main import app
from app import database
import pytest

client = TestClient(app)

@pytest.fixture(scope="module", autouse=True)
def setup_db():
    database.init_db()
    import os
    os.makedirs("uploads", exist_ok=True)


def test_read_main():
    """Check that the app starts and returns a 200 on health or root."""
    # Assuming there might be a health check or just checking documentation endpoint or 404 is fine to ensure it's running.
    # But usually a health endpoint is best. Let's try to hit a known endpoint from the PRD/Impl plan.
    # Impl plan mentioned: GET /folders
    response = client.get("/folders")
    assert response.status_code == 200
    assert isinstance(response.json(), list)

def test_health_check_if_exists():
    """Optional: Check health endpoint if it was implemented."""
    response = client.get("/health")
    if response.status_code != 404:
         assert response.status_code == 200

def test_create_folder_and_upload_validation():
    # 1. Create a folder
    response = client.post("/folders", json={"name": "Test Folder"})
    # It might fail if it exists, so handle that
    if response.status_code == 400:
        # Get the existing one or delete it? Let's just assume we can get it via list
        folders = client.get("/folders").json()
        folder_id = next(f["id"] for f in folders if f["name"] == "Test Folder")
    else:
        assert response.status_code == 200
        folder_id = response.json()["id"]

    # 2. Try uploading a text file (Should Fail)
    files = {"file": ("test.txt", b"some text", "text/plain")}
    response = client.post(f"/upload/{folder_id}", files=files)
    assert response.status_code == 400
    assert "Only PDF files" in response.json()["detail"]

    # 3. Try uploading a PDF (Should Succeed with 'processing')
    # We need a dummy PDF content. 
    # Minimal PDF heaer is %PDF-1.4 ...
    dummy_pdf = b"%PDF-1.4\n1 0 obj\n<<\n/Type /Catalog\n/Pages 2 0 R\n>>\nendobj\n2 0 obj\n<<\n/Kids [3 0 R]\n/Count 1\n/Type /Pages\n>>\nendobj\n3 0 obj\n<<\n/MediaBox [0 0 612 792]\n/Type /Page\n/Parent 2 0 R\n/Resources <<\n/Font <<\n/F1 <<\n/Type /Font\n/Subtype /Type1\n/BaseFont /Helvetica\n>>\n>>\n>>\n/Contents 4 0 R\n>>\nendobj\n4 0 obj\n<<\n/Length 55\n>>\nstream\nBT\n/F1 12 Tf\n72 712 Td\n(Hello World) Tj\nET\nendstream\nendobj\nxref\n0 5\n0000000000 65535 f\n0000000009 00000 n\n0000000058 00000 n\n0000000115 00000 n\n0000000300 00000 n\ntrailer\n<<\n/Size 5\n/Root 1 0 R\n>>\nstartxref\n405\n%%EOF"
    
    files = {"file": ("test.pdf", dummy_pdf, "application/pdf")}
    response = client.post(f"/upload/{folder_id}", files=files)
    assert response.status_code == 200
    assert response.json()["status"] == "processing"

