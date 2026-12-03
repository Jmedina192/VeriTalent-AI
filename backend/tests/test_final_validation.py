"""
Project: VeriTalent AI
Course: CMSC 495 - Computer Science Capstone
Author: Karen Miller
Role: Integration Lead
Date: December 3, 2026

Description:
Additional automated validation tests for the Unit 8
final release of VeriTalent AI.

These tests address gaps identified in the baseline
code coverage report and evaluate input validation,
AI service failures, credential handling, PDF security,
and application error handling.

All tests use synthetic data and simulated AI responses.
No external Gemini API requests are required.

Baseline:
33 automated tests passed.
Statement coverage: 86.84%.
Combined statement and branch coverage: 85%.
"""

import base64
from io import BytesIO
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from pypdf import PdfWriter
from reportlab.pdfgen import canvas

from backend.app.main import app
from backend.app.services import gemini_service
from backend.app.services import pdf_service


client = TestClient(app)


# ============================================================
# HELPER FUNCTIONS
# ============================================================

def valid_payload():
    """Return a valid synthetic comparison request."""
    return {
        "job_description": "Seeking an experienced Python developer.",
        "resume_text": "Developed software applications using Python.",
        "required_skills": ["Python"]
    }


def valid_gemini_request():
    """Return a valid synthetic Gemini request."""
    return gemini_service.ComparisonRequest(
        resume="Developed software applications using Python.",
        job="Seeking an experienced Python developer.",
        required_skills=["Python"]
    )


def pdf_payload(pdf_data):
    """Return a base64-encoded synthetic PDF request."""
    return {
        "job_description": "Seeking an experienced Python developer.",
        "pdf_base64": base64.b64encode(pdf_data).decode("utf-8"),
        "required_skills": ["Python"]
    }


# ============================================================
# TEST 1: Reject duplicate required skills
# ============================================================

def test_api_rejects_duplicate_skills():
    """Reject duplicate skills regardless of capitalization."""
    payload = valid_payload()
    payload["required_skills"] = ["Python", "python"]

    response = client.post("/api/v1/compare", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"] == (
        "Required skills must be unique and nonempty"
    )


# ============================================================
# TEST 2: Reject blank required skills
# ============================================================

def test_api_rejects_blank_skills():
    """Reject required skills containing only whitespace."""
    payload = valid_payload()
    payload["required_skills"] = ["Python", "   "]

    response = client.post("/api/v1/compare", json=payload)

    assert response.status_code == 422
    assert response.json()["detail"] == (
        "Required skills must be unique and nonempty"
    )


# ============================================================
# TEST 3: Reject invalid AI results
# ============================================================

def test_api_handles_invalid_ai_results(monkeypatch):
    """Return HTTP 502 when AI response validation fails."""

    def fake_compare(request):
        raise ValueError("Invalid AI response")

    monkeypatch.setattr(
        gemini_service,
        "compare_with_gemini",
        fake_compare
    )

    response = client.post(
        "/api/v1/compare",
        json=valid_payload()
    )

    assert response.status_code == 502
    assert response.json()["detail"] == (
        "AI evaluation returned invalid results"
    )


# ============================================================
# TEST 4: Handle unavailable AI service
# ============================================================

def test_api_handles_unavailable_ai_service(monkeypatch):
    """Return HTTP 503 without exposing internal error details."""

    def fake_compare(request):
        raise RuntimeError("Simulated internal service failure")

    monkeypatch.setattr(
        gemini_service,
        "compare_with_gemini",
        fake_compare
    )

    response = client.post(
        "/api/v1/compare",
        json=valid_payload()
    )

    assert response.status_code == 503
    assert response.json()["detail"] == (
        "AI evaluation is temporarily unavailable"
    )
    assert "Simulated internal service failure" not in response.text


# ============================================================
# TEST 5: Handle missing Gemini credentials
# ============================================================

def test_missing_gemini_api_key(monkeypatch):
    """Verify that missing credentials produce a controlled error."""
    monkeypatch.setattr(gemini_service, "client", None)
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)

    with pytest.raises(RuntimeError, match="Gemini API key not found"):
        gemini_service.get_gemini_client()


# ============================================================
# TEST 6: Verify Gemini client initialization
# ============================================================

def test_gemini_client_initialization(monkeypatch):
    """Verify lazy client initialization without external requests."""
    fake_client = object()

    monkeypatch.setattr(gemini_service, "client", None)
    monkeypatch.setenv("GEMINI_API_KEY", "synthetic-test-key")

    def fake_client_factory(api_key):
        assert api_key == "synthetic-test-key"
        return fake_client

    monkeypatch.setattr(
        gemini_service.genai,
        "Client",
        fake_client_factory
    )

    result = gemini_service.get_gemini_client()

    assert result is fake_client
    assert gemini_service.client is fake_client

    # Verify that the initialized client is reused.
    assert gemini_service.get_gemini_client() is fake_client


# ============================================================
# TEST 7: Reject empty Gemini responses
# ============================================================

@pytest.mark.parametrize("empty_response", ["", None])
def test_empty_gemini_response(monkeypatch, empty_response):
    """Reject empty or missing AI response text."""

    fake_client = SimpleNamespace(
        models=SimpleNamespace(
            generate_content=lambda **kwargs: SimpleNamespace(
                text=empty_response
            )
        )
    )

    monkeypatch.setattr(gemini_service, "client", fake_client)

    with pytest.raises(ValueError, match="Empty Gemini response"):
        gemini_service.compare_with_gemini(valid_gemini_request())


# ============================================================
# TEST 8: Reject malformed Gemini responses
# ============================================================

def test_malformed_gemini_response(monkeypatch):
    """Reject AI responses that do not contain valid JSON."""

    fake_client = SimpleNamespace(
        models=SimpleNamespace(
            generate_content=lambda **kwargs: SimpleNamespace(
                text="This is not valid JSON."
            )
        )
    )

    monkeypatch.setattr(gemini_service, "client", fake_client)

    with pytest.raises(ValueError):
        gemini_service.compare_with_gemini(valid_gemini_request())


# ============================================================
# TEST 9: Reject encrypted PDF files
# ============================================================

def test_encrypted_pdf():
    """Verify that password-protected PDFs are rejected."""
    output = BytesIO()
    writer = PdfWriter()

    writer.add_blank_page(width=612, height=792)
    writer.encrypt("synthetic-password")
    writer.write(output)

    with pytest.raises(ValueError, match="Encrypted PDF"):
        pdf_service.extract_pdf_text(output.getvalue())


# ============================================================
# TEST 10: Reject PDF files containing no pages
# ============================================================

def test_pdf_without_pages():
    """Verify that a PDF containing no pages is rejected."""
    output = BytesIO()
    writer = PdfWriter()
    writer.write(output)

    with pytest.raises(ValueError, match="PDF contains no pages"):
        pdf_service.extract_pdf_text(output.getvalue())


# ============================================================
# TEST 11: Reject corrupted PDF files
# ============================================================

def test_corrupted_pdf():
    """Verify controlled handling of malformed PDF structures."""
    corrupted_pdf = b"%PDF-1.4\nInvalid PDF content"

    with pytest.raises(ValueError, match="Unable to read PDF resume"):
        pdf_service.extract_pdf_text(corrupted_pdf)


# ============================================================
# TEST 12: Verify PDF endpoint error handling
# ============================================================

def test_api_handles_pdf_extraction_failure():
    """Verify that invalid PDF content returns HTTP 422."""
    payload = pdf_payload(b"This is not a PDF document.")

    response = client.post(
        "/api/v1/compare-pdf",
        json=payload
    )

    assert response.status_code == 422
    assert response.json()["detail"] == "Invalid or empty PDF file."


# ============================================================
# TEST 13: Reject insufficient extracted resume text
# ============================================================

def test_api_rejects_short_pdf_resume():
    """Reject PDFs whose extracted text is below the input limit."""
    output = BytesIO()

    pdf = canvas.Canvas(output, pagesize=(612, 792))
    pdf.drawString(50, 700, "Python")
    pdf.save()

    response = client.post(
        "/api/v1/compare-pdf",
        json=pdf_payload(output.getvalue())
    )

    assert response.status_code == 422
    assert "resume_text" in response.json()["detail"]