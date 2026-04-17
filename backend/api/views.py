import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from drf_spectacular.utils import extend_schema, OpenApiExample
from drf_spectacular.types import OpenApiTypes


TIMING_LABELS = ['early', 'optimal', 'late']


def build_sample_model():
    data = {
        'temperature': [20, 25, 30, 22, 28, 35, 18, 24],
        'humidity':    [60, 70, 80, 65, 75, 55, 50, 72],
        'rainfall':    [10, 20, 30, 15, 25, 5,  8,  22],
        'soil_moisture': [40, 50, 60, 45, 55, 35, 30, 52],
        'label':       [0,  1,  2,  0,  1,  2,  0,  1],
    }
    df = pd.DataFrame(data)
    X = df[['temperature', 'humidity', 'rainfall', 'soil_moisture']]
    y = df['label']
    model = RandomForestClassifier(n_estimators=10, random_state=42)
    model.fit(X, y)
    return model


_model = build_sample_model()


@extend_schema(
    summary='Predict crop timing',
    description=(
        'Accepts current weather and soil conditions and returns a ML-based prediction '
        'of the optimal timing for planting or harvesting: **early**, **optimal**, or **late**. '
        'Uses a RandomForest classifier trained on sample agricultural data.'
    ),
    request={
        'application/json': {
            'type': 'object',
            'properties': {
                'temperature':  {'type': 'number', 'description': 'Air temperature in °C', 'example': 26},
                'humidity':     {'type': 'number', 'description': 'Relative humidity (%)', 'example': 68},
                'rainfall':     {'type': 'number', 'description': 'Rainfall in mm', 'example': 18},
                'soil_moisture':{'type': 'number', 'description': 'Soil moisture (%)', 'example': 47},
            },
            'required': ['temperature', 'humidity', 'rainfall', 'soil_moisture'],
        }
    },
    responses={
        200: {
            'type': 'object',
            'properties': {
                'timing':       {'type': 'string', 'enum': ['early', 'optimal', 'late'], 'description': 'Predicted timing category'},
                'confidence':   {'type': 'number', 'description': 'Confidence score for the prediction (0–1)'},
                'probabilities':{
                    'type': 'object',
                    'properties': {
                        'early':   {'type': 'number'},
                        'optimal': {'type': 'number'},
                        'late':    {'type': 'number'},
                    },
                    'description': 'Class probabilities for all timing categories',
                },
                'input': {
                    'type': 'object',
                    'description': 'Echo of the input values used for prediction',
                    'properties': {
                        'temperature':   {'type': 'number'},
                        'humidity':      {'type': 'number'},
                        'rainfall':      {'type': 'number'},
                        'soil_moisture': {'type': 'number'},
                    },
                },
            },
        },
        400: {
            'type': 'object',
            'properties': {
                'error': {'type': 'string', 'description': 'Validation error message'},
            },
        },
    },
    examples=[
        OpenApiExample(
            'Optimal conditions',
            summary='Typical optimal timing scenario',
            value={'temperature': 26, 'humidity': 68, 'rainfall': 18, 'soil_moisture': 47},
            request_only=True,
        ),
        OpenApiExample(
            'Hot and dry (late risk)',
            summary='High temperature, low rainfall scenario',
            value={'temperature': 35, 'humidity': 55, 'rainfall': 5, 'soil_moisture': 35},
            request_only=True,
        ),
    ],
    tags=['Predictions'],
)
@api_view(['POST'])
def predict_timing(request):
    try:
        temperature = float(request.data.get('temperature', 25))
        humidity = float(request.data.get('humidity', 65))
        rainfall = float(request.data.get('rainfall', 15))
        soil_moisture = float(request.data.get('soil_moisture', 45))
    except (TypeError, ValueError):
        return Response(
            {'error': 'All fields must be numeric: temperature, humidity, rainfall, soil_moisture'},
            status=status.HTTP_400_BAD_REQUEST,
        )

    features = pd.DataFrame([[temperature, humidity, rainfall, soil_moisture]],
                            columns=['temperature', 'humidity', 'rainfall', 'soil_moisture'])

    prediction_idx = _model.predict(features)[0]
    probabilities = _model.predict_proba(features)[0]
    timing_label = TIMING_LABELS[prediction_idx]
    confidence = round(float(probabilities[prediction_idx]), 4)

    return Response({
        'timing': timing_label,
        'confidence': confidence,
        'probabilities': {
            TIMING_LABELS[i]: round(float(p), 4)
            for i, p in enumerate(probabilities)
        },
        'input': {
            'temperature': temperature,
            'humidity': humidity,
            'rainfall': rainfall,
            'soil_moisture': soil_moisture,
        },
    })
