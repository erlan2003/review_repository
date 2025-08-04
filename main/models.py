from django.db import models

class GasStation(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255, blank=True)  # необязательно
    code = models.CharField(max_length=20, unique=True)  # уникальный код АЗС

    def __str__(self):
        return f"{self.name} ({self.code})"


class Terminal(models.Model):
    gas_station = models.ForeignKey(GasStation, on_delete=models.CASCADE, related_name='terminals')
    terminal_id = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return f"Терминал {self.terminal_id} – {self.gas_station.name}"


class Review(models.Model):
    terminal = models.ForeignKey(Terminal, on_delete=models.CASCADE, related_name='reviews')
    rating = models.IntegerField(choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Оценка {self.rating} от {self.terminal.terminal_id} ({self.created_at.date()})"