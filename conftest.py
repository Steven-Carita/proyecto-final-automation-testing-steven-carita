import pytest

@pytest.fixture
def posts_data():
    return {
        "userId": 3 ,
        "title": "Posteo de prueba",
        "body": "Este es un posteo de prueba para la API JSONPLACEHOLDER"
        
    }


@pytest.fixture
def users_data():
    return{
        "name": "steven carita",
        "username":"sty",
        "email":"stevencarita9818@gmail.com"
    }


def pytest_html_report_title(report):
    report.title = "API JSONPLACEHOLDER - POST"
    
    
def pytest_html_report_title(report):
    report.title = "REPORTE DE PRUEBAS - API JSONPLACEHOLDER"