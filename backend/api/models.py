from django.db import models


class Farm(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255)
    area_hectares = models.FloatField()
    owner = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class SoilRecord(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='soil_records')
    ph_level = models.FloatField()
    nitrogen = models.FloatField()
    phosphorus = models.FloatField()
    potassium = models.FloatField()
    moisture_percent = models.FloatField()
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"SoilRecord for {self.farm.name} at {self.recorded_at}"


class WeatherRecord(models.Model):
    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='weather_records')
    temperature_celsius = models.FloatField()
    humidity_percent = models.FloatField()
    rainfall_mm = models.FloatField()
    wind_speed_kmh = models.FloatField()
    recorded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"WeatherRecord for {self.farm.name} at {self.recorded_at}"


class CropRecord(models.Model):
    CROP_STAGE_CHOICES = [
        ('planting', 'Planting'),
        ('germination', 'Germination'),
        ('vegetative', 'Vegetative'),
        ('flowering', 'Flowering'),
        ('harvesting', 'Harvesting'),
    ]

    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='crop_records')
    crop_name = models.CharField(max_length=255)
    variety = models.CharField(max_length=255, blank=True)
    planting_date = models.DateField()
    expected_harvest_date = models.DateField(null=True, blank=True)
    stage = models.CharField(max_length=50, choices=CROP_STAGE_CHOICES, default='planting')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.crop_name} on {self.farm.name}"


class Recommendation(models.Model):
    RECOMMENDATION_TYPE_CHOICES = [
        ('planting', 'Planting'),
        ('irrigation', 'Irrigation'),
        ('fertilization', 'Fertilization'),
        ('harvest', 'Harvest'),
        ('pest_control', 'Pest Control'),
    ]

    farm = models.ForeignKey(Farm, on_delete=models.CASCADE, related_name='recommendations')
    crop_record = models.ForeignKey(
        CropRecord, on_delete=models.SET_NULL, null=True, blank=True, related_name='recommendations'
    )
    recommendation_type = models.CharField(max_length=50, choices=RECOMMENDATION_TYPE_CHOICES)
    message = models.TextField()
    confidence_score = models.FloatField(default=0.0)
    recommended_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.recommendation_type} recommendation for {self.farm.name}"
