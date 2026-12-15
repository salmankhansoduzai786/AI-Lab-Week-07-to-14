from app import app
from predictor import FEATURES
with app.test_client() as client:
    assert client.get('/').status_code == 200
    for values, expected, status in [([5.1,3.5,1.4,.2],'Setosa',200),([6.3,3.3,6,2.5],'Virginica',200),(['bad',3,1,.2],'Enter a numeric value',400)]:
        response = client.post('/',data=dict(zip(FEATURES,values)))
        assert response.status_code == status and expected in response.get_data(as_text=True)
        print(status, expected)
