from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from .models import Car


class CarAPITestCase(APITestCase):
    def setUp(self):
        self.car = Car.objects.create(brand="Toyota", model="Camry", year=2020)

    def test_create_car(self):
        response = self.client.post(
            reverse("car-list"),
            {"brand": "BMW", "model": "X5", "year": 2024},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Car.objects.count(), 2)
        self.assertEqual(response.data["brand"], "BMW")

    def test_list_cars(self):
        response = self.client.get(reverse("car-list"))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["model"], "Camry")

    def test_retrieve_car(self):
        response = self.client.get(reverse("car-detail", args=[self.car.id]))

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data["brand"], "Toyota")

    def test_update_car(self):
        response = self.client.put(
            reverse("car-detail", args=[self.car.id]),
            {"brand": "Honda", "model": "Accord", "year": 2022},
            format="json",
        )

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.car.refresh_from_db()
        self.assertEqual(self.car.brand, "Honda")
        self.assertEqual(self.car.model, "Accord")
        self.assertEqual(self.car.year, 2022)

    def test_delete_car(self):
        response = self.client.delete(reverse("car-detail", args=[self.car.id]))

        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Car.objects.count(), 0)

