import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch, MagicMock
import tempfile
import os

# Import the app - assuming it's in api/main.py or similar
from api.routes.tools import router as tools_router
from fastapi import FastAPI

app = FastAPI()
app.include_router(tools_router, prefix="/api")

client = TestClient(app)

class TestToolRoutes:
    
    @patch('api.models.db.session')
    def test_create_tool_success(self, mock_db, tmp_path):
        """Test successful tool creation with valid data"""
        # Setup mock database
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        mock_session.add.return_value = None
        mock_session.commit.return_value = None
        mock_session.refresh.return_value = None
        
        # Create mock tool object with required fields
        mock_tool = MagicMock()
        mock_tool.id = 1
        mock_tool.name = "Test Tool"
        mock_tool.slug = "test-tool"
        mock_tool.description = "A great testing tool"
        mock_tool.website_url = "https://example.com"
        mock_tool.category_id = 1
        mock_tool.screenshot_url = "https://example.com/screenshot.png"
        mock_db.__enter__.return_value.refresh.return_value = mock_tool
        
        # Prepare valid payload
        payload = {
            "name": "Test Tool",
            "description": "A great testing tool",
            "website_url": "https://example.com", 
            "category_id": 1,
            "screenshot_url": "https://example.com/screenshot.png"
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "Test Tool"
        assert data["slug"] == "test-tool"

    def test_create_tool_empty_name(self):
        """Test tool creation with empty name should fail"""
        payload = {
            "name": "",
            "description": "A tool with no name",
            "website_url": "https://example.com",
            "category_id": 1
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code == 422

    def test_create_tool_invalid_url(self):
        """Test tool creation with invalid website URL"""
        payload = {
            "name": "Test Tool",
            "description": "A great testing tool",
            "website_url": "not-a-url",
            "category_id": 1
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code == 422

    def test_create_tool_missing_required_fields(self):
        """Test tool creation with missing required fields"""
        payload = {
            "name": "Test Tool"
            # Missing description, website_url, category_id
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code == 422

    @patch('api.models.db.session')
    def test_create_tool_duplicate_detection(self, mock_db):
        """Test duplicate tool detection"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        
        # Simulate duplicate slug generation
        mock_session.scalar.return_value = True  # slug already exists
        
        payload = {
            "name": "Test Tool",
            "description": "A great testing tool",
            "website_url": "https://example.com",
            "category_id": 1
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code != 500  # Should handle gracefully

    @patch('api.models.db.session')
    def test_list_tools_pagination(self, mock_db):
        """Test tool listing with pagination"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        
        # Mock pagination data
        mock_tools = [MagicMock(id=i, name=f"Tool {i}") for i in range(1, 6)]
        mock_session.exec.return_value.offset.return_value.limit.return_value.all.return_value = mock_tools
        mock_session.scalar.return_value = 10  # total count
        
        response = client.get("/api/tools?page=1&limit=5")
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert len(data["data"]) == 5
        assert data["total"] == 10
        assert data["page"] == 1
        assert data["limit"] == 5

    @patch('api.models.db.session')
    def test_list_tools_category_filter(self, mock_db):
        """Test tool listing with category filter"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        
        # Mock category filter
        mock_tools = [MagicMock(name="Design Tool", category_id=2)]
        mock_session.exec.return_value.where.return_value.all.return_value = mock_tools
        
        response = client.get("/api/tools?category=2")
        assert response.status_code == 200

    @patch('api.models.db.session')
    def test_search_tools_by_name(self, mock_db):
        """Test tool search by name"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        
        # Mock search results
        mock_tools = [MagicMock(name="Test Project", description="Great testing tool")]
        mock_session.exec.return_value.where.return_value.all.return_value = mock_tools
        
        response = client.get("/api/tools?search=test+project")
        assert response.status_code == 200

    @patch('api.models.db.session')
    def test_search_tools_by_description(self, mock_db):
        """Test tool search by description"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        
        mock_tools = [MagicMock(description="Amazing testing framework")]
        mock_session.exec.return_value.where.return_value.all.return_value = mock_tools
        
        response = client.get("/api/tools?search=testing+framework")
        assert response.status_code == 200

    def test_tool_name_too_long(self):
        """Test tool creation with name exceeding length limit"""
        long_name = "A" * 81  # Assuming 80 char limit
        payload = {
            "name": long_name,
            "description": "Test tool",
            "website_url": "https://example.com",
            "category_id": 1
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code == 422

    def test_category_id_validation(self):
        """Test category ID validation"""
        payload = {
            "name": "Test Tool",
            "description": "Valid tool",
            "website_url": "https://example.com",
            "category_id": 999  # Non-existent category
        }
        
        response = client.post("/api/tools", json=payload)
        # Should validate category exists - may return 422 or 400
        assert response.status_code != 500

    def test_screenshot_url_format(self):
        """Test screenshot URL format validation"""
        payload = {
            "name": "Test Tool",
            "description": "Test tool",
            "website_url": "https://example.com",
            "category_id": 1,
            "screenshot_url": "invalid-url-format"
        }
        
        response = client.post("/api/tools", json=payload)
        assert response.status_code == 422

    @patch('api.models.db.session')
    def test_empty_search_results(self, mock_db):
        """Test search with no results"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        mock_session.exec.return_value.where.return_value.all.return_value = []
        
        response = client.get("/api/tools?search=nonexistent")
        assert response.status_code == 200
        data = response.json()
        if isinstance(data, dict):
            assert len(data.get("data", [])) == 0
        else:
            assert len(data) == 0

    @patch('api.models.db.session')
    def test_invalid_pagination_params(self, mock_db):
        """Test pagination with invalid parameters"""
        mock_session = MagicMock()
        mock_db.return_value = mock_session
        
        response = client.get("/api/tools?page=0&limit=abc")
        assert response.status_code != 500  # Should handle gracefully